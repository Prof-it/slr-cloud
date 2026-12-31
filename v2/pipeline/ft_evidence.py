#!/usr/bin/env python3
"""R2 evidence packs for full-text screening (automated keyword search, no eligibility
suggestion). For every record of the selected batches:

  - PDF facts: pages, text extractable, record title found on the first pages,
    whole-volume suspicion
  - cloud providers named (with pages), multi-cloud and hybrid terms
  - security governance terms per dimension D2-D6 (codebook §6), and passages where a
    multi-cloud/provider term and a governance term co-occur (snippet + PDF page)
  - framework / standard names (ST2 cue), review cues, protection cues
  - source type and year from the metadata (year window checked automatically)

Outputs (in --out):
  r2_evidence.csv          one row per record, for filtering outside Rayyan
  r2_import_rayyan.ris     import for the reviewer's own R2 review: evidence header above
                           the abstract, neutral filter keywords (ev-...), no R1 decision
  pdf/<file>.pdf           copies of the PDFs with colour highlights (originals untouched)

Highlight colours: yellow = providers / multi-cloud / hybrid; green = security
governance terms; blue = framework and standard names; orange = protection cues.

Usage (TL's machine):
  python3 ft_evidence.py --export A.zip --export B.zip --batches ft-batch-2,ft-batch-3 \
     --pdf-dir FULLTEXT --dedup 02_records_deduplicated.csv \
     --check c1.csv --check c2.csv --out OUTDIR [--no-highlight]
"""
import argparse, csv, html, io, os, re, subprocess, sys, zipfile, collections

DATE_FROM, DATE_TO = 2020, 2026

def term_rx(term):
    toks = []
    for tok in term.split():
        trunc = tok.endswith('*')
        sub = [re.escape(x) for x in tok.rstrip('*').split('-')]
        toks.append(r'[\s\-]?'.join(sub) + (r'\w*' if trunc else ''))
    return r'[\s\-]+'.join(toks)

def rx(terms):
    return re.compile(r'(?<![\w])(' + '|'.join(term_rx(t) for t in terms) + r')(?![\w])', re.I)

CR_TY = {'journal-article': 'JOUR', 'proceedings-article': 'CONF', 'book-chapter': 'CHAP', 'book': 'BOOK',
         'monograph': 'BOOK', 'dissertation': 'THES', 'report': 'RPRT'}

def ris_type(cr_type, doc_type):
    if CR_TY.get(cr_type): return CR_TY[cr_type]
    d = (doc_type or '').lower()
    if 'thesis' in d or 'dissertation' in d: return 'THES'
    if 'book part' in d or 'bookitem' in d or 'chapter' in d: return 'CHAP'
    if 'book' in d or 'monograph' in d: return 'BOOK'
    if 'conference' in d: return 'CONF'
    if 'wire' in d or 'news' in d: return 'NEWS'
    if 'trade' in d: return 'MGZN'
    if 'article' in d or 'journal' in d: return 'JOUR'
    return 'GEN'

PROVIDERS = {
    'AWS': ['AWS', 'Amazon Web Services', 'Amazon EC2', 'Amazon S3'],
    'Azure': ['Azure', 'Microsoft Azure'],
    'Google Cloud': ['Google Cloud', 'GCP', 'Google Cloud Platform'],
    'Alibaba Cloud': ['Alibaba Cloud', 'Aliyun'],
    'Oracle Cloud': ['Oracle Cloud', 'OCI'],
    'IBM Cloud': ['IBM Cloud'],
    'Tencent Cloud': ['Tencent Cloud'],
    'Huawei Cloud': ['Huawei Cloud'],
    'DigitalOcean': ['DigitalOcean'],
}
RX_PROV = {k: rx(v) for k, v in PROVIDERS.items()}
MULTI = ['multi-cloud', 'multicloud', 'multi cloud', 'cross-cloud', 'cross cloud', 'inter-cloud', 'intercloud',
         'cloud federation', 'federated cloud*', 'multiple cloud provider*', 'multiple cloud service provider*',
         'multiple CSPs', 'heterogeneous cloud*', 'hybrid multi-cloud', 'polycloud', 'sky computing']
RX_MULTI = rx(MULTI)
RX_HYBRID = rx(['hybrid cloud*', 'hybrid environment*', 'hybrid infrastructure*'])
DIMS = {
    'D2': ['governance', 'oversight', 'accountab*', 'decision right*', 'risk strategy'],
    'D3': ['security polic*', 'access polic*', 'policy enforcement', 'policy as code', 'policy-as-code', 'guardrail*',
           'compliance', 'configuration baseline*', 'configuration drift', 'OPA', 'Rego'],
    'D4': ['shared responsibilit*', 'responsibility model', 'SSRM', 'key management', 'BYOK', 'HYOK',
           'service level agreement*', 'SLA'],
    'D5': ['security posture', 'posture management', 'CSPM', 'risk assessment*', 'security monitoring',
           'continuous monitoring', 'SIEM', 'audit log*', 'telemetry'],
    'D6': ['identity federation', 'federated identit*', 'identity management', 'identity and access management',
           'IAM', 'single sign-on', 'SSO', 'SAML', 'OIDC', 'OpenID Connect', 'OAuth', 'identity provider*', 'IdP'],
}
RX_DIM = {k: rx(v) for k, v in DIMS.items()}
FRAMEWORKS = ['ISO 27001', 'ISO/IEC 27001', 'ISO 27002', 'ISO 27017', 'ISO 27018', 'ISO/IEC 27017', 'NIST CSF',
              'Cybersecurity Framework', 'NIST SP 800*', 'Cloud Controls Matrix', 'CCM', 'CSA STAR', 'BSI C5', 'C5',
              'COBIT', 'SOC 2', 'FedRAMP', 'GDPR', 'HIPAA', 'PCI DSS', 'CIS Controls', 'ENISA', 'EUCS', 'DORA', 'NIS2']
RX_FW = rx(FRAMEWORKS)
REVIEW = ['systematic literature review', 'systematic review', 'literature review', 'mapping study', 'scoping review',
          'PRISMA', 'survey of']
RX_REVIEW = rx(REVIEW)
PROTECT = ['encrypt*', 'decrypt*', 'cryptograph*', 'ciphertext', 'homomorphic', 'attribute-based encryption',
           'intrusion detection', 'anomaly detection', 'detection rate', 'false positive*', 'accuracy', 'F1-score',
           'F1 score', 'precision and recall', 'latency', 'throughput', 'deep learning', 'neural network*',
           'convolutional', 'LSTM', 'load balancing', 'task scheduling', 'makespan']
RX_PROT = rx(PROTECT)

def clean(s):
    return re.sub(r'\s+', ' ', s or '').strip()

def pages_text(path):
    """List of page texts; (pages, error)."""
    if path.endswith('.html'):
        t = re.sub(r'<[^>]+>', ' ', open(path, encoding='utf-8', errors='ignore').read())
        return [html.unescape(t)], None
    try:
        import pymupdf
        with pymupdf.open(path) as d:
            return [p.get_text() for p in d], None
    except Exception as e:
        try:
            out = subprocess.run(['pdftotext', '-q', '-layout', path, '-'], capture_output=True, text=True, timeout=120).stdout
            return out.split('\f'), None
        except Exception as e2:
            return [], f'{e} / {e2}'

def hits(rx_, pages):
    c, pg = 0, []
    for i, t in enumerate(pages, 1):
        n = len(rx_.findall(t))
        if n:
            c += n
            pg.append(i)
    return c, pg

def pg_str(pg, k=6):
    return ','.join(map(str, pg[:k])) + ('…' if len(pg) > k else '')

def cooc(pages, rx_d, window=350, maxn=2):
    """Passages where a multi-cloud/provider term and a dimension term are close."""
    out = []
    for i, t in enumerate(pages, 1):
        t1 = clean(t)
        anchors = [m.start() for m in RX_MULTI.finditer(t1)]
        for r in RX_PROV.values():
            anchors += [m.start() for m in r.finditer(t1)]
        if not anchors:
            continue
        for m in rx_d.finditer(t1):
            if any(abs(m.start() - a) <= window for a in anchors):
                s = max(0, m.start() - 110); e = min(len(t1), m.end() + 110)
                out.append((i, '…' + t1[s:e].replace('"', "'") + '…'))
                break
        if len(out) >= maxn:
            break
    return out

def source_note(doc_type, venue, pages_n, title_found):
    flags = []
    d = (doc_type or '').lower()
    if 'thesis' in d or 'dissertation' in d: flags.append('ev-source-thesis')
    if ('news' in d or 'trade' in d or 'wire' in d or 'periodical' in d) and 'academic journal' not in d:
        flags.append('ev-source-news-or-trade')
    if 'book' in d and 'conference' not in (venue or '').lower(): flags.append('ev-source-book-or-chapter')
    if pages_n and pages_n > 60 and not title_found: flags.append('ev-pdf-whole-volume-or-book')
    return flags

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--export', action='append', required=True)
    ap.add_argument('--batches', required=True)
    ap.add_argument('--pdf-dir', required=True)
    ap.add_argument('--dedup', required=True)
    ap.add_argument('--check', action='append', default=[])
    ap.add_argument('--out', required=True)
    ap.add_argument('--no-highlight', action='store_true')
    ap.add_argument('--split', help='CSV with record_id, R2, portion: adds keywords R2-<id>, portion-<n> and writes one import per R2')
    ap.add_argument('--highlight-only', action='store_true', help='only (re)build missing highlighted PDFs')
    ap.add_argument('--time-budget', type=int, default=0, help='stop highlighting after N seconds (resume later)')
    a = ap.parse_args()
    batches = set(a.batches.split(','))
    os.makedirs(os.path.join(a.out, 'pdf'), exist_ok=True)

    dedup = {r['record_id']: r for r in csv.DictReader(open(a.dedup, encoding='utf-8'))}
    check = {}
    for c in a.check:
        for r in csv.DictReader(open(c, encoding='utf-8')):
            check[r['record_id']] = r
    files = set(os.listdir(a.pdf_dir))

    recs = []
    for z in a.export:
        zf = zipfile.ZipFile(z)
        for r in csv.DictReader(io.TextIOWrapper(zf.open('articles.csv'), encoding='utf-8')):
            b = r['keywords'].split(';')[0]
            if b in batches:
                recs.append(r)
    print(f'{len(recs)} records in {sorted(batches)}', file=sys.stderr)

    if a.highlight_only:
        import time
        t0, done = time.time(), 0
        for r in recs:
            key = r['key'].replace('rayyan-', '')
            src = os.path.join(a.pdf_dir, key + '.pdf')
            dst = os.path.join(a.out, 'pdf', key + '.pdf')
            ok = os.path.exists(dst)
            if ok:
                try:
                    import pymupdf; pymupdf.open(dst).close()
                except Exception:
                    ok = False
            if key + '.pdf' in files and not ok:
                highlight(src, dst); done += 1
                if a.time_budget and time.time() - t0 > a.time_budget:
                    break
        left = sum(1 for r in recs if r['key'].replace('rayyan-', '') + '.pdf' in files
                   and not os.path.exists(os.path.join(a.out, 'pdf', r['key'].replace('rayyan-', '') + '.pdf')))
        print(f'highlighted {done}, still missing {left}')
        return

    split = {}
    if a.split:
        for x in csv.DictReader(open(a.split, encoding='utf-8')):
            split[x['record_id']] = (x['R2'], x['portion'])
    per_r2 = collections.defaultdict(list)

    rows, ris = [], []
    for n, r in enumerate(recs, 1):
        key = r['key'].replace('rayyan-', '')
        rid = (re.search(r'record_id: (\S+)', r['notes']) or [None, ''])[1]
        batch = r['keywords'].split(';')[0]
        pdf = next((f for f in (key + '.pdf', key + '.html') if f in files), '')
        pages, err = pages_text(os.path.join(a.pdf_dir, pdf)) if pdf else ([], 'no file')
        text_ok = sum(len(p.strip()) for p in pages) > 500
        title_words = [w for w in re.findall(r'[a-z]{5,}', (r['title'] or '').lower())][:8]
        first = ' '.join(pages[:3]).lower()
        title_found = bool(title_words) and sum(w in first for w in title_words) / len(title_words) >= 0.7

        prov = {k: hits(v, pages) for k, v in RX_PROV.items()}
        prov = {k: v for k, v in prov.items() if v[0]}
        mc, mc_pg = hits(RX_MULTI, pages)
        hy, hy_pg = hits(RX_HYBRID, pages)
        dims = {k: hits(v, pages) for k, v in RX_DIM.items()}
        co = {k: cooc(pages, v) for k, v in RX_DIM.items()}
        fw = collections.Counter(m.group(1) for p in pages for m in RX_FW.finditer(p))
        fw_pg = hits(RX_FW, pages)[1]
        rv, rv_pg = hits(RX_REVIEW, pages[:3] if pages else [])
        pr = collections.Counter(m.group(1).lower() for p in pages for m in RX_PROT.finditer(p))
        prn = sum(pr.values())

        d = dedup.get(rid, {})
        ck = check.get(rid, {})
        year = ck.get('cr_year') or r['year'] or d.get('year', '')
        try:
            y_out = not (DATE_FROM <= int(str(year)[:4]) <= DATE_TO)
        except ValueError:
            y_out = False

        kw = [batch]
        if rid in split:
            kw += ['R2-' + split[rid][0], 'portion-' + split[rid][1]]
        if not pdf: kw.append('ev-no-fulltext-file')
        elif not text_ok: kw.append('ev-no-text-layer')
        elif not title_found: kw.append('ev-title-not-found-on-first-pages')
        kw.append('ev-providers-' + ('0' if not prov else '1' if len(prov) == 1 else '2plus'))
        kw.append('ev-multicloud-terms-' + ('0' if mc == 0 else 'low' if mc < 5 else 'high'))
        if hy and not mc and len(prov) < 2: kw.append('ev-hybrid-terms-only')
        co_dims = [k for k, v in co.items() if v]
        kw += ['ev-cooc-' + k for k in co_dims] or ['ev-cooc-none']
        if fw: kw.append('ev-frameworks-named')
        if rv: kw.append('ev-review-cues')
        gov_total = sum(v[0] for v in dims.values())
        if prn >= 40 and prn > gov_total: kw.append('ev-protection-cues-outweigh-governance-terms')
        if y_out: kw.append('ev-year-outside-window')
        kw += source_note(d.get('doc_type', ''), d.get('venue', ''), len(pages), title_found)
        kw += [k for k in r['keywords'].split(';')[1:] if k.startswith(('flag-', 'citation-search', 'audit-', 'ta-adjudicated'))]

        top = lambda c, k=4: ', '.join(f'{t} {v}' for t, v in c.most_common(k))
        hdr = (f'[R2 EVIDENCE: automated keyword search, no eligibility suggestion] '
               f'PDF {pdf or "none"}{f", {len(pages)} pp" if pages else ""}'
               f'{"" if title_found or not pdf else ", record title NOT found on pp. 1-3"}'
               f'{", no text layer" if pdf and not text_ok else ""}. '
               f'Providers: {"; ".join(f"{k} {v[0]}x (p. {pg_str(v[1])})" for k, v in prov.items()) or "none"}. '
               f'Multi-cloud terms: {mc}{f" (p. {pg_str(mc_pg)})" if mc else ""}; hybrid terms: {hy}. '
               f'Governance terms: {", ".join(f"{k} {v[0]}" for k, v in dims.items())}. '
               f'Frameworks named: {top(fw) or "none"}. '
               f'Protection cues: {prn}{f" ({top(pr)})" if prn else ""}. '
               f'Review cues on pp. 1-3: {"yes" if rv else "no"}. '
               f'Year (metadata): {year}{" OUTSIDE WINDOW" if y_out else ""}.')
        for k, v in co.items():
            for p, s in v:
                hdr += f' [{k} + multi-cloud/provider, p. {p}: "{s}"]'
        if not co_dims:
            hdr += ' [No passage where a multi-cloud or provider term and a governance term co-occur.]'
        # keep only neutral hints from earlier headers (metadata, source type, TL's own note);
        # drop T/A history with other screeners' decisions, so R2 sees no earlier verdicts
        ab = r['abstract'] or ''
        parts = re.split(r'\s?----(?:\s|$)', ab)
        pre, body = (' '.join(parts[:-1]), parts[-1]) if len(parts) > 1 else ('', ab)
        keep = re.findall(r'\[(?:METADATA CHECK|SOURCE TYPE)[^\]]*\]', pre)
        note = re.search(r'TL note for full text: (.*?)(?:\. T/A history:|$)', pre)
        if note: keep.append(f'[TL note at T/A: {note.group(1)}]')
        if keep: hdr += ' ' + ' '.join(keep)
        lines = [f'TY  - {ris_type(ck.get("cr_type", ""), d.get("doc_type", ""))}', f'TI  - {clean(r["title"])}']
        lines += [f'AU  - {x.strip()}' for x in (r['authors'] or '').split(' and ') if x.strip()]
        for tag, f in (('PY', 'year'), ('JO', 'journal'), ('DO', 'doi'), ('UR', 'url')):
            if r.get(f): lines.append(f'{tag}  - {clean(r[f])}')
        lines.append(f'AB  - {hdr} ==== {clean(body)}')
        lines += [f'KW  - {k}' for k in dict.fromkeys(kw)]
        lines.append(f'N1  - record_id: {rid} | pdf_file: {pdf} | R1 review id: {key}')
        lines.append('ER  - ')
        ris.append('\n'.join(lines))
        if rid in split:
            per_r2[split[rid][0]].append(ris[-1])

        rows.append({'batch': batch, 'r1_rayyan_id': key, 'record_id': rid, 'title': clean(r['title']), 'pdf': pdf,
                     'pages': len(pages), 'title_found': title_found, 'text_ok': text_ok,
                     'providers': ';'.join(prov), 'n_providers': len(prov), 'multicloud_hits': mc, 'hybrid_hits': hy,
                     **{f'{k}_hits': v[0] for k, v in dims.items()},
                     'cooc_dims': ';'.join(co_dims), 'frameworks': top(fw, 8), 'review_cues': bool(rv),
                     'protection_hits': prn, 'year': year, 'year_outside': y_out, 'keywords': ';'.join(kw)})

        if pdf.endswith('.pdf') and text_ok and not a.no_highlight:
            highlight(os.path.join(a.pdf_dir, pdf), os.path.join(a.out, 'pdf', pdf))
        if n % 20 == 0:
            print(f'  {n}/{len(recs)}', file=sys.stderr)

    with open(os.path.join(a.out, 'r2_evidence.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    open(os.path.join(a.out, 'r2_import_rayyan.ris'), 'w', encoding='utf-8').write('\n\n'.join(ris) + '\n')
    for k, v in per_r2.items():
        open(os.path.join(a.out, f'r2_import_rayyan_{k}.ris'), 'w', encoding='utf-8').write('\n\n'.join(v) + '\n')
        print(f'R2 {k}: {len(v)} records', file=sys.stderr)
    c = collections.Counter(k for r in rows for k in r['keywords'].split(';') if k.startswith('ev-'))
    print('\n'.join(f'{k}: {v}' for k, v in sorted(c.items())))

COLOURS = {'prov': (1, 0.92, 0.2), 'gov': (0.55, 0.9, 0.55), 'fw': (0.55, 0.75, 1), 'prot': (1, 0.7, 0.4)}
HL_TERMS = {
    'prov': [t for v in PROVIDERS.values() for t in v] + ['multi-cloud', 'multicloud', 'multi cloud', 'cross-cloud',
             'inter-cloud', 'cloud federation', 'federated cloud', 'hybrid cloud', 'multiple cloud'],
    'gov': ['governance', 'oversight', 'accountab', 'shared responsibilit', 'responsibility model', 'key management',
            'security polic', 'access polic', 'policy enforcement', 'policy as code', 'policy-as-code', 'guardrail',
            'compliance', 'security posture', 'posture management', 'CSPM', 'risk assessment', 'security monitoring',
            'identity federation', 'federated identit', 'identity management', 'single sign-on', 'SAML', 'OAuth',
            'OpenID Connect', 'identity provider'],
    'fw': ['ISO 27001', 'ISO/IEC 27001', 'ISO 27017', 'ISO/IEC 27017', 'NIST CSF', 'Cybersecurity Framework',
           'Cloud Controls Matrix', 'CSA STAR', 'BSI C5', 'COBIT', 'SOC 2', 'FedRAMP', 'NIST SP 800'],
    'prot': ['encryption', 'cryptograph', 'intrusion detection', 'detection rate', 'accuracy', 'homomorphic'],
}

def highlight(src, dst):
    import pymupdf
    try:
        doc = pymupdf.open(src)
    except Exception:
        return
    for page in doc:
        for an in list(page.annots() or []):
            if an.type[0] in (0, 2, 8, 9, 10, 11, 15):  # text, free text, highlight, underline, squiggly, strike, ink
                page.delete_annot(an)
        low = page.get_text().lower()
        if not low.strip():
            continue
        for cls, terms in HL_TERMS.items():
            for t in terms:
                if t.lower() not in low:
                    continue
                for q in page.search_for(t, quads=True)[:40]:
                    h = page.add_highlight_annot(q)
                    h.set_colors(stroke=COLOURS[cls]); h.set_info(title='automated keyword highlight', content=cls)
                    h.update()
    tmp = dst + '.part'
    doc.save(tmp, garbage=1, deflate=True)
    os.replace(tmp, dst)
    doc.close()

if __name__ == '__main__':
    main()
