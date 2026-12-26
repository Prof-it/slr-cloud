"""Build ft-batch-3 Rayyan import from TL's T/A adjudication export.

Inclusion into batch 3:
  - SS-SHK / part B conflicts: TL adjudicates as third reviewer; Included/Maybe -> full text
  - open SS-TL records: TL's decision is his own vote, not an adjudication.
    SS and TL agree -> that outcome; still disagree -> full text (README rule 2)
  - citation search (snowball_reviews.py): candidates from reviews' reference lists
    (PRISMA "other methods"), straight to full text
  - source-type audit: agreed T/A exclusions with a source-type reason whose record
    type is book / chapter / conference, re-assessed at full text under rule P8
RIS TY taken from Crossref type, else from source doc_type / OpenAlex type, else GEN.
Source-type flags (P8) are added to every record.
"""
import csv, re, sys, collections

import argparse, os, zipfile, io
ap = argparse.ArgumentParser()
ap.add_argument('--adj-zip', required=True, help='Rayyan export of the TL adjudication review')
ap.add_argument('--dedup', required=True)
ap.add_argument('--check', required=True, help='ta_conflicts_metadata_check.csv')
ap.add_argument('--ta-dir', required=True, help='ta_consolidation (for the source-type audit)')
ap.add_argument('--snowball', required=True, help='snowball output folder')
ap.add_argument('--cs-zip', help='Rayyan export of the citation-search T/A review (SS, TL)')
ap.add_argument('--out', required=True)
ap.add_argument('--log', required=True)
args = ap.parse_args()
DEDUP, CHECK, OUT, LOG = args.dedup, args.check, args.out, args.log
_z = zipfile.ZipFile(args.adj_zip)
ADJ_ROWS = list(csv.DictReader(io.TextIOWrapper(_z.open('articles.csv'), encoding='utf-8')))

dedup = {r['record_id']: r for r in csv.DictReader(open(DEDUP, encoding='utf-8'))}
check = {r['record_id']: r for r in csv.DictReader(open(CHECK, encoding='utf-8'))}

CR = {'journal-article': 'JOUR', 'proceedings-article': 'CONF', 'book-chapter': 'CHAP',
      'book': 'BOOK', 'monograph': 'BOOK', 'edited-book': 'BOOK', 'dissertation': 'THES',
      'report': 'RPRT', 'posted-content': 'GEN'}

def src_type(dt):
    d = dt.lower()
    if 'thesis' in d or 'dissertation' in d: return 'THES'
    if 'book part' in d or 'bookitem' in d or 'chapter' in d: return 'CHAP'
    if 'book' in d or 'monograph' in d: return 'BOOK'
    if 'conference' in d: return 'CONF'
    if 'working paper' in d or 'report' in d: return 'RPRT'
    if 'wire' in d or 'news' in d: return 'NEWS'
    if 'trade' in d: return 'MGZN'
    if 'dataset' in d: return 'DATA'
    if 'academic journal' in d or 'article' in d: return 'JOUR'
    return 'GEN'

def ris_type(rid):
    t = CR.get(check.get(rid, {}).get('cr_type', ''), '')
    return t or src_type(dedup.get(rid, {}).get('doc_type', ''))


SERIES = re.compile(r'lecture notes|communications in computer and information science|'
                    r'advances in intelligent systems and computing|smart innovation|'
                    r'springer proceedings|ifip advances|procedia|proceedings|conference|'
                    r'symposium|workshop', re.I)
HINT = {
    'flag-proceedings-series': 'conference paper published in a book series: treat as a peer-reviewed conference paper',
    'flag-book-or-chapter': 'book or chapter: eligible only if the publisher or volume documents peer review; practitioner books are excluded',
    'flag-thesis': 'thesis: not peer reviewed; look for a published paper from it',
    'flag-news': 'news or trade item: check whether it is research at all',
    'flag-whole-volume': 'the record is a whole proceedings volume, not a single paper: exclude with other-explain-in-note ("whole volume, not a single study")',
}
FLAG_NAME = {
    'flag-proceedings-series': 'flag-book-series-conference-paper-counts-as-peer-reviewed',
    'flag-book-or-chapter': 'flag-book-or-chapter-eligible-only-if-peer-review-documented',
    'flag-thesis': 'flag-thesis-not-peer-reviewed-find-published-paper',
    'flag-news': 'flag-news-or-trade-item-check-if-research',
    'flag-whole-volume': 'flag-whole-proceedings-volume-exclude-with-note',
    'flag-zenodo': 'flag-zenodo-copy-screen-journal-version-if-any',
    'flag-no-doi': 'flag-no-doi-check-source-and-peer-review',
    'flag-doi-found': 'flag-doi-found-by-crossref-check-version',
    'flag-doi': 'flag-doi-differs-at-crossref-check-record',
    'flag-no-match': 'flag-not-found-at-crossref-check-source',
    'flag-title': 'flag-title-differs-at-crossref-check-record',
    'flag-type': 'flag-type-differs-at-crossref-check-source-type',
    'flag-year': 'flag-year-differs-at-crossref-checked-by-tl',
    'flag-first-author': 'flag-first-author-differs-at-crossref-check-record',
    'flag-venue': 'flag-venue-differs-at-crossref-check-source',
    'flag-preprint': 'flag-preprint-find-peer-reviewed-version',
    'flag-notice': 'flag-crossref-notice-check-retraction-or-correction',
}
VOLUME = re.compile(r'international conference|proceedings of|symposium on', re.I)

def source_flags(ty, venue):
    if ty in ('CHAP', 'BOOK'):
        return ['flag-proceedings-series' if SERIES.search(venue or '') else 'flag-book-or-chapter']
    if ty == 'THES': return ['flag-thesis']
    if ty in ('NEWS', 'MGZN'): return ['flag-news']
    return []

def meta_hint(c):
    """Hint text from a verify_metadata.py row."""
    if not c: return ''
    f = [x for x in (c.get('flags') or '').split(',') if x and x != 'ok']
    msg = []
    if 'notice' in f: msg.append('Crossref notice: ' + c.get('cr_notices', ''))
    if 'no-doi' in f and 'no-match' in f: msg.append('no DOI, not found at Crossref: probably thesis, repository or trade item')
    elif 'no-doi' in f: msg.append('no DOI' + (', Crossref suggests ' + c['suggested_doi'] if c.get('suggested_doi') else ''))
    elif 'no-match' in f: msg.append('not found at Crossref')
    if 'title' in f: msg.append('title differs at Crossref: ' + c.get('cr_title', '')[:150])
    if 'year' in f: msg.append(f"year differs at Crossref: {c.get('cr_year')}")
    if 'first-author' in f: msg.append('first author differs at Crossref')
    if 'venue' in f: msg.append('venue differs at Crossref: ' + c.get('cr_venue', '')[:100])
    if 'zenodo' in (c.get('doi') or '').lower() or 'zenodo' in (c.get('cr_venue') or '').lower():
        msg.append('only a Zenodo deposit: peer review not guaranteed')
    return '[METADATA CHECK: ' + '; '.join(msg) + ']' if msg else ''

def ris_record(ty, title, authors, fields, abstract, kws, rid):
    lines = [f'TY  - {ty}', f'TI  - {title}']
    lines += [f'AU  - {x.strip()}' for x in (authors or '').split(' and ') if x.strip()]
    for tag, v in fields:
        if v: lines.append(f'{tag}  - {v}')
    lines.append(f'AB  - {abstract}')
    seen = []
    for k in kws:
        k = FLAG_NAME.get(k, k)
        if k not in seen: seen.append(k)
    lines += [f'KW  - {k}' for k in seen]
    lines.append(f'N1  - record_id: {rid}')
    lines.append('ER  - ')
    return '\n'.join(lines)

out, log, stats = [], [], collections.Counter()
for a in ADJ_ROWS:
    notes = a['notes']
    rid = re.search(r'record_id: (\S+)', notes).group(1)
    m = re.search(r'RAYYAN-INCLUSION: \{"Tianxiang"=>"(\w+)"\}', notes)
    dec = m.group(1) if m else 'Undecided'
    ctype = a['keywords'].split(';')[0]
    labels = (re.search(r'RAYYAN-LABELS: ([^|]*)', notes) or [None, ''])[1].strip()
    reasons = (re.search(r'RAYYAN-EXCLUSION-REASONS: ([^|]*)', notes) or [None, ''])[1].strip()
    un = re.search(r'USER-NOTES: \{"Tianxiang"=>\[(.*)\]\}', notes)
    tlnote = un.group(1).strip('"').replace('\\"', '"') if un else ''

    ss = re.search(r'SS: (\w+)', a['abstract']).group(1)
    if ctype == 'consensus-SS-TL' and dec in ('Included', 'Maybe') and ss == 'Excluded':
        res, why = 'fulltext', 'SS-TL no consensus (SS exclude, TL include) -> full text per rule 2'
    elif ctype == 'consensus-SS-TL' and dec in ('Included', 'Maybe'):
        res, why = 'fulltext', 'SS-TL consensus include'
    elif ctype == 'consensus-SS-TL' and dec == 'Excluded' and ss == 'Included':
        res, why = 'fulltext', 'SS-TL no consensus (SS include, TL exclude) -> full text per rule 2'
    elif ctype == 'consensus-SS-TL' and dec == 'Excluded':
        res, why = 'excluded', 'SS-TL consensus exclude'
    elif dec in ('Included', 'Maybe'):
        res, why = 'fulltext', 'TL adjudicated include'
    elif dec == 'Excluded':
        res, why = 'excluded', 'TL adjudicated exclude'
    else:
        res, why = 'UNDECIDED', 'no TL decision'
    stats[(ctype, dec, res)] += 1
    log.append({'record_id': rid, 'rayyan_id': a['key'].replace('rayyan-', ''),
                'conflict_type': ctype, 'tl_decision': dec, 'resolution': res,
                'reason': why, 'tl_labels': labels, 'tl_exclusion_reasons': reasons})
    if res != 'fulltext':
        continue

    ty = ris_type(rid)
    abst = a['abstract']
    body = abst.split('---- ', 1)[1] if '---- ' in abst else abst
    pre = abst.split('---- ', 1)[0].strip() if '---- ' in abst else ''
    meta = re.search(r'\[METADATA CHECK:[^\]]*\]', pre)
    sf = source_flags(ty, a['journal'] or dedup.get(rid, {}).get('venue', ''))
    hdr = f'[ft-batch-3 | {why}] TL: {dec}'
    if labels: hdr += f'; label {labels}'
    if reasons and dec == 'Excluded': hdr += f'; TL reasons {reasons}'
    if tlnote: hdr += f'. TL note for full text: {tlnote}'
    hdr += '. T/A history: ' + re.sub(r'\s*\[METADATA CHECK:[^\]]*\]', '', pre)
    if meta: hdr += ' ' + meta.group(0)
    if sf: hdr += ' [SOURCE TYPE: ' + HINT[sf[0]] + ']'
    kws = ['ft-batch-3', 'ta-adjudicated', ctype] + [k for k in a['keywords'].split(';')[1:] if k] + sf
    if 'no consensus' in why: kws.append('ssTL-no-consensus')
    for l in filter(None, (x.strip() for x in labels.split(','))):
        kws.append('TA-' + l.split(' ')[0])
    authors = a['authors'] or dedup.get(rid, {}).get('authors', '')
    out.append(ris_record(ty, a['title'], authors,
        [('PY', a['year']), ('JO', a['journal']), ('VL', a['volume']), ('IS', a['issue']),
         ('SP', a['pages']), ('SN', a['issn']), ('PB', a['publisher']), ('DO', a['doi']), ('UR', a['url'])],
        f'{hdr} ---- {body}', kws, rid))
    stats['TY ' + ty] += 1
    stats['part: adjudicated'] += 1

# ---------------------------------------------------------------- citation search
OA_TY = {'article': 'JOUR', 'review': 'JOUR', 'conference-paper': 'CONF', 'proceedings-article': 'CONF',
         'book-chapter': 'CHAP', 'book': 'BOOK'}
sb_check = {r['record_id']: r for r in csv.DictReader(open(os.path.join(args.snowball, 'snowball_candidates_check.csv'), encoding='utf-8'))}
rev_title = {r['record_id']: r['title'] for r in csv.DictReader(open(os.path.join(args.snowball, 'snowball_reviews_resolved.csv'), encoding='utf-8'))}
for c in csv.DictReader(open(os.path.join(args.snowball, 'snowball_candidates.csv'), encoding='utf-8')):
    rid = 'OPENALEX:' + c['openalex_id']
    ck = sb_check.get(rid, {})
    ty = CR.get(ck.get('cr_type', ''), '') or OA_TY.get(c['type'], 'GEN')
    sf = source_flags(ty, c['venue'])
    revs = c['citing_reviews'].split(';')
    hdr = (f'[ft-batch-3 | citation search: cited by {len(revs)} review(s) in our corpus; '
           f'facet match {c["facet"]}; not found by the database search] Cited by: '
           + ' / '.join(rev_title.get(r, r)[:90] for r in revs) + '.')
    mh = meta_hint(ck)
    if mh: hdr += ' ' + mh
    if c['has_abstract'] != 'y': hdr += ' [No abstract in OpenAlex: decide from the full text.]'
    if sf: hdr += ' [SOURCE TYPE: ' + HINT[sf[0]] + ']'
    fl = [x for x in (ck.get('flags') or '').split(',') if x and x != 'ok']
    kws = ['ft-batch-3', 'citation-search', 'facet-' + c['facet']] + ['flag-' + x for x in fl] + sf
    out.append(ris_record(ty, c['title'], c['authors'],
        [('PY', c['year']), ('JO', c['venue']), ('DO', c['doi']), ('UR', 'https://openalex.org/' + c['openalex_id'])],
        f'{hdr} ---- {c["abstract"]}', kws, rid))
    log.append({'record_id': rid, 'rayyan_id': '', 'conflict_type': 'citation-search', 'tl_decision': '',
                'resolution': 'fulltext', 'reason': 'citation search, facet ' + c['facet'],
                'tl_labels': '', 'tl_exclusion_reasons': ''})
    stats['TY ' + ty] += 1
    stats['part: citation-search'] += 1

# ---------------------------------------------------------------- citation search, T/A screened
# 62 references with a Facet A term but no Facet B term, screened at T/A by SS and TL
# (protocol 9.3). Both include -> full text. Conflicts were resolved by consensus
# (TL agreed with SS's exclusions; SS's three inclusions are settled in writing and,
# if she keeps them, go to full text by rule 2 and are added then).
if args.cs_zip:
    zc = zipfile.ZipFile(args.cs_zip)
    cs_art = list(csv.DictReader(io.TextIOWrapper(zc.open('articles.csv'), encoding='utf-8')))
    cs_log = sorted(csv.DictReader(io.TextIOWrapper(zc.open('customizations_log.csv'), encoding='utf-8')),
                    key=lambda x: x['created_at'])
    st = collections.defaultdict(lambda: collections.defaultdict(dict))
    for x in cs_log:
        u = 'SS' if 'sahel' in x['user_email'] else 'TL'
        st[x['article_id']][u][x['key']] = x['value']
    refs = {r['openalex_id']: r for r in csv.DictReader(open(os.path.join(args.snowball, 'snowball_references.csv'), encoding='utf-8'))}
    for a in cs_art:
        k = a['key'].replace('rayyan-', '')
        d = {u: st[k].get(u, {}) for u in ('SS', 'TL')}
        inc = {u: d[u].get('included') in ('1', '0') for u in d}
        labels = sorted({l.strip('"') for u in d for l, v in d[u].items()
                         if l.startswith('"') and not l.startswith('"__EXR__') and v == '1'})
        rid = re.search(r'record_id: (\S+)', a['notes']).group(1)
        if not (inc['SS'] and inc['TL']):
            log.append({'record_id': rid, 'rayyan_id': k, 'conflict_type': 'citation-search-ta',
                        'tl_decision': 'Included' if inc['TL'] else 'Excluded',
                        'resolution': 'excluded' if not (inc['SS'] or inc['TL']) else 'consensus-pending-or-excluded',
                        'reason': 'citation-search T/A, SS ' + ('I' if inc['SS'] else 'E') + ' / TL ' + ('I' if inc['TL'] else 'E'),
                        'tl_labels': ';'.join(labels), 'tl_exclusion_reasons': ''})
            continue
        r = refs.get(rid.replace('OPENALEX:', ''), {})
        ty = OA_TY.get(r.get('type', ''), 'GEN')
        sf = source_flags(ty, r.get('venue', ''))
        body = a['abstract'].split('---- ', 1)[-1]
        hdr = ('[ft-batch-3 | citation search, screened at title/abstract by SS and TL: both include] '
               'T/A labels: ' + (', '.join(labels) or 'none') + '.')
        if not body.strip(): hdr += ' [No abstract in OpenAlex: decide from the full text.]'
        if sf: hdr += ' [SOURCE TYPE: ' + HINT[sf[0]] + ']'
        kws = ['ft-batch-3', 'citation-search-ta'] + ['TA-' + l.split(' ')[0] for l in labels] + sf
        out.append(ris_record(ty, a['title'], a['authors'] or r.get('authors', ''),
            [('PY', a['year']), ('JO', a['journal'] or r.get('venue', '')), ('DO', a['doi'] or r.get('doi', '')),
             ('UR', 'https://openalex.org/' + rid.replace('OPENALEX:', ''))],
            f'{hdr} ---- {body}', kws, rid))
        log.append({'record_id': rid, 'rayyan_id': k, 'conflict_type': 'citation-search-ta', 'tl_decision': 'Included',
                    'resolution': 'fulltext', 'reason': 'citation-search T/A, both include',
                    'tl_labels': ';'.join(labels), 'tl_exclusion_reasons': ''})
        stats['TY ' + ty] += 1
        stats['part: citation-search-ta'] += 1

# ---------------------------------------------------------------- source-type audit
SRC_REASON = re.compile(r'peer|research|publication', re.I)
SRC_TYPE = re.compile(r'book|chapter|conference|proceed', re.I)
ta = []
for r in csv.DictReader(open(os.path.join(args.ta_dir, 'ta_excluded.csv'), encoding='utf-8')):
    ta.append((r['record_id'], r['exclusion_reasons'], f"SS: {r['SS']} / TL: {r['TL']} / SHK: {r['SHK']}; rule {r['rule']}"))
for r in csv.DictReader(open(os.path.join(args.ta_dir, 'partB_excluded.csv'), encoding='utf-8')):
    ta.append((r['rid'], r['ss_reason'] + ',' + r['pb_reason'], f"SS: {r['ss']} / {r['who']}: {r['pb']}"))
for rid, reasons, hist in ta:
    d = dedup.get(rid)
    if not d or not SRC_REASON.search(reasons) or not SRC_TYPE.search(d['doc_type']):
        continue
    ty = src_type(d['doc_type'])
    sf = source_flags(ty, d['venue']) or (['flag-proceedings-series'] if ty == 'CONF' else [])
    if VOLUME.search(d['title']): sf = ['flag-whole-volume']
    hdr = (f'[ft-batch-3 | source-type audit: agreed T/A exclusion for a source-type reason, '
           f're-assessed under the book/chapter/thesis rule] T/A: {hist}; reasons {reasons.strip(",")}.')
    if sf: hdr += ' [SOURCE TYPE: ' + HINT[sf[0]] + ']'
    kws = ['ft-batch-3', 'audit-source-type'] + sf
    out.append(ris_record(ty, d['title'], d['authors'],
        [('PY', d['year']), ('JO', d['venue']), ('DO', d['doi']), ('UR', d['url'])],
        f'{hdr} ---- {d["abstract"]}', kws, rid))
    log.append({'record_id': rid, 'rayyan_id': '', 'conflict_type': 'audit-source-type', 'tl_decision': '',
                'resolution': 'fulltext', 'reason': 'source-type audit (P8)', 'tl_labels': '',
                'tl_exclusion_reasons': reasons})
    stats['TY ' + ty] += 1
    stats['part: audit-source-type'] += 1

open(OUT, 'w', encoding='utf-8').write('\n\n'.join(out) + '\n')
with open(LOG, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(log[0].keys())); w.writeheader(); w.writerows(log)
for k, v in sorted(stats.items(), key=str): print(k, v)
print('records in batch 3:', len(out))
