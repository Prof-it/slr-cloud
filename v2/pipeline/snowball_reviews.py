#!/usr/bin/env python3
"""Recall check and citation search via the reference lists of topical reviews.

PRISMA 2020: records found here belong to "identification via other methods
(citation searching)" and go straight to full-text assessment (ft-batch-3).

Steps
  1. resolve each review in OpenAlex (DOI, else title search with similarity >= 0.9)
  2. fetch its referenced works (blocks of 50)
  3. apply the pipeline rules: 2020-01-01..2026-11-30, English, eligible type, not retracted
  4. deduplicate against the whole ingested corpus (DOI, else normalised title >= 0.9)
  5. facet test with the executed search strings ST1-V1c / ST2-c on title + abstract
     (EBSCO subject terms SU are not available in OpenAlex)
  6. write candidates, a full reference log, a random sample of non-matching
     references for a manual relevance check (seed fixed), and a summary

Two modes
  --build-input DEDUP_CSV --ta-dir DIR
                            write the review list: review-type titles that at least
                            one T/A screener judged in scope
  (default)                 run the citation search

Standard library only. Usage:
  python3 snowball_reviews.py --build-input 02_records_deduplicated.csv --ta-dir ta_consolidation --reviews reviews.csv
  python3 snowball_reviews.py --reviews reviews.csv --corpus 01_records_ingested.csv \
      --out snowball --mailto you@example.org
"""
import argparse, csv, json, os, random, re, sys, time, unicodedata
import urllib.parse, urllib.request, urllib.error
from difflib import SequenceMatcher

API = 'https://api.openalex.org'
DATE_FROM, DATE_TO = '2020-01-01', '2026-11-30'
KEEP_TYPES = {'article', 'review', 'conference-paper', 'proceedings-article',
              'book-chapter', 'book'}   # book kept, flagged at full text (P8)
SEED = 20261226
SAMPLE_N = 50

# ---------------------------------------------------------------- facets ----
FACET_A = ['multi-cloud', 'multicloud', 'multi cloud', 'cross-cloud', 'cross cloud',
           'inter-cloud', 'intercloud', 'cloud federation', 'federated cloud*',
           'multiple cloud provider*', 'multiple cloud service provider*',
           'heterogeneous cloud*', 'hybrid multi-cloud']
FACET_B = ['governance', 'compliance', 'accountab*', 'oversight', 'policy enforcement',
           'policy as code', 'policy-as-code', 'policy management', 'guardrail*',
           'configuration drift', 'shared responsibilit*', 'responsibility model',
           'key management', 'security posture', 'CSPM', 'posture management',
           'security monitoring', 'identity federation', 'federated identit*',
           'identity management', 'identity and access management', 'single sign-on']
FACET_B_TI_EXTRA = ['security']                       # ST1-V1c: title only
ST2_B = ['ISO 27001', 'ISO/IEC 27001', 'ISO27001', 'NIST CSF', 'Cybersecurity Framework',
         'Cloud Controls Matrix', 'security framework*', 'governance framework*',
         'ISO 27002', 'ISO/IEC 27002', 'ISO 27005', 'ISO/IEC 27005', 'ISO27005',
         'ISO 27017', 'ISO 27018', 'NIST SP 800*', 'COBIT', 'CSA STAR', 'BSI C5',
         'FedRAMP', 'SOC 2', 'security standard*', 'compliance framework*',
         'control framework*', 'risk assessment method*', 'risk assessment framework*']
ST2_C = ['compar*', 'mapping', 'benchmark*', 'gap analysis', 'coverage',
         'standards and guidelines', 'standards and frameworks', 'frameworks and standards']
ST2_C_TI_EXTRA = ['review']                           # ST2-c: title only

REVIEW_TITLE = re.compile(r'\b(systematic (literature )?review|literature review|survey|'
                          r'mapping study|scoping review|state[- ]of[- ]the[- ]art|review)\b', re.I)


def term_rx(term):
    parts = []
    for tok in re.split(r'\s+', term.strip()):
        trunc = tok.endswith('*')
        tok = tok.rstrip('*')
        sub = [re.escape(s) for s in tok.split('-')]
        p = r'[\s\-]?'.join(sub)                     # multi-cloud ~ multi cloud ~ multicloud
        parts.append(p + (r'\w*' if trunc else ''))
    return r'(?<!\w)' + r'[\s\-]+'.join(parts) + r'(?!\w)'


def any_rx(terms):
    return re.compile('|'.join(term_rx(t) for t in terms), re.I)


RX_A = any_rx(FACET_A)
RX_B = any_rx(FACET_B)
RX_B_TI = any_rx(FACET_B + FACET_B_TI_EXTRA)
RX_CLOUD = re.compile(r'(?<!\w)cloud(?!\w)', re.I)
RX_ST2B = any_rx(ST2_B)
RX_ST2C = any_rx(ST2_C)
RX_ST2C_TI = any_rx(ST2_C + ST2_C_TI_EXTRA)


def facets(ti, ab):
    ti, ab = ti or '', ab or ''
    st1 = bool((RX_A.search(ti) or RX_A.search(ab)) and (RX_B_TI.search(ti) or RX_B.search(ab)))
    st2 = bool((RX_CLOUD.search(ti) or RX_CLOUD.search(ab))
               and (RX_ST2B.search(ti) or RX_ST2B.search(ab))
               and (RX_ST2C_TI.search(ti) or RX_ST2C.search(ab)))
    return st1, st2


def facets_title_only(ti):
    """No abstract available: the title (TI) part of the executed strings alone,
    i.e. ST1 = A(TI) AND B(TI, incl. 'security'); ST2 = cloud AND B2 AND C2 (TI)."""
    ti = ti or ''
    return (bool(RX_A.search(ti) and RX_B_TI.search(ti)),
            bool(RX_CLOUD.search(ti) and RX_ST2B.search(ti) and RX_ST2C_TI.search(ti)))


# --------------------------------------------------------------- helpers ----
def norm_doi(d):
    d = (d or '').strip().lower()
    d = re.sub(r'^(https?://(dx\.)?doi\.org/|doi:)', '', d)
    return d


def norm_title(t):
    t = unicodedata.normalize('NFKD', t or '').encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', ' ', t.lower()).strip()


def sim(a, b):
    return SequenceMatcher(None, a, b).ratio()


def abstract_from_index(inv):
    if not inv:
        return ''
    pos = [(i, w) for w, idx in inv.items() for i in idx]
    return ' '.join(w for _, w in sorted(pos))


class OpenAlex:
    def __init__(self, mailto, cache_file):
        self.mailto, self.cache_file = mailto, cache_file
        self.cache = json.load(open(cache_file)) if os.path.exists(cache_file) else {}
        self.n = 0

    def get(self, path, params):
        params = dict(params, mailto=self.mailto)
        url = API + path + '?' + urllib.parse.urlencode(params, safe=':|,')
        if url in self.cache:
            return self.cache[url]
        for attempt in range(5):
            try:
                req = urllib.request.Request(url, headers={'User-Agent': f'slr-cloud snowball (mailto:{self.mailto})'})
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = json.load(r)
                self.cache[url] = data
                self.n += 1
                if self.n % 25 == 0:
                    self.save()
                time.sleep(0.15)
                return data
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    self.cache[url] = None
                    return None
                if e.code in (429, 500, 502, 503, 504):
                    time.sleep(2 ** attempt)
                    continue
                raise
            except urllib.error.URLError:
                time.sleep(2 ** attempt)
        raise RuntimeError('OpenAlex not reachable: ' + url)

    def save(self):
        json.dump(self.cache, open(self.cache_file, 'w'))


SEL_REVIEW = 'id,doi,display_name,publication_year,referenced_works'
SEL_WORK = ('id,doi,display_name,publication_year,publication_date,type,language,'
            'is_retracted,abstract_inverted_index,primary_location,authorships')


def resolve_review(oa, row):
    doi = norm_doi(row['doi'])
    if doi:
        w = oa.get('/works/doi:' + doi, {'select': SEL_REVIEW})
        if w:
            return w, 'doi'
    res = oa.get('/works', {'search': row['title'][:250], 'per-page': 5, 'select': SEL_REVIEW})
    best, score = None, 0
    for w in (res or {}).get('results', []):
        s = sim(norm_title(w.get('display_name')), norm_title(row['title']))
        if s > score:
            best, score = w, s
    if best and score >= 0.9:
        return best, f'title({score:.2f})'
    return None, f'unresolved(best {score:.2f})'


def fetch_works(oa, ids):
    out = {}
    ids = [i.rsplit('/', 1)[-1] for i in ids]
    for k in range(0, len(ids), 50):
        block = ids[k:k + 50]
        res = oa.get('/works', {'filter': 'openalex:' + '|'.join(block), 'per-page': 50,
                                'select': SEL_WORK})
        for w in (res or {}).get('results', []):
            out[w['id'].rsplit('/', 1)[-1]] = w
    return out


def rule_status(w):
    d = w.get('publication_date') or f"{w.get('publication_year') or 0}-01-01"
    if not (DATE_FROM <= d <= DATE_TO):
        return 'rule:out-of-period'
    if w.get('is_retracted'):
        return 'rule:retracted'
    if (w.get('language') or 'en') != 'en':
        return 'rule:language'
    if w.get('type') not in KEEP_TYPES:
        return 'rule:type-' + str(w.get('type'))
    return 'ok'


def first_last(name):
    p = (name or '').split()
    return f"{p[-1]}, {' '.join(p[:-1])}" if len(p) > 1 else (name or '')


# ------------------------------------------------------------ build input ---
SOURCE_ONLY = re.compile(r'multi|governance|technical|study design|other', re.I)


def ta_status(ta_dir):
    """T/A outcome per record_id from the consolidation files (fixed names)."""
    st = {}
    def rd(name):
        return list(csv.DictReader(open(os.path.join(ta_dir, name), encoding='utf-8')))
    for r in rd('ta_fulltext.csv'): st[r['record_id']] = 'fulltext'
    for r in rd('partB_fulltext.csv'): st[r['rid']] = 'fulltext'
    for r in rd('ta_excluded.csv'): st[r['record_id']] = 'excl:' + r['exclusion_reasons']
    for r in rd('partB_excluded.csv'): st[r['rid']] = 'excl:' + r['ss_reason'] + ',' + r['pb_reason']
    for r in rd('ta_consensus_SS-TL_resolved.csv'): st[r['record_id']] = 'conflict'
    for r in rd('ta_adjudication_TL_resolution.csv'): st[r['record_id']] = 'conflict'
    return st


def build_input(dedup_csv, ta_dir, out_csv):
    """Reviews (by title) that at least one T/A screener judged in scope:
    sent to full text, or a conflict (>= 1 include), or excluded for source type only.
    Reviews that both screeners excluded on topic are not used."""
    st = ta_status(ta_dir)
    rows = []
    for r in csv.DictReader(open(dedup_csv, encoding='utf-8')):
        if not REVIEW_TITLE.search(r['title']):
            continue
        s = st.get(r['record_id'], 'not-screened')
        if s in ('fulltext', 'conflict') or (s.startswith('excl:') and not SOURCE_ONLY.search(s)):
            rows.append({'record_id': r['record_id'], 'doi': r['doi'], 'title': r['title'],
                         'year': r['year'], 'venue': r['venue'], 'ta_status': s.split(':')[0]})
    with open(out_csv, 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print(f'{len(rows)} reviews written to {out_csv} ({sum(1 for r in rows if r["doi"])} with DOI)')


# ------------------------------------------------------------------- run ----
def run(a):
    os.makedirs(a.out, exist_ok=True)
    oa = OpenAlex(a.mailto, os.path.join(a.out, 'openalex_cache.json'))
    reviews = list(csv.DictReader(open(a.reviews, encoding='utf-8')))

    corpus_doi, corpus_title = {}, {}
    for r in csv.DictReader(open(a.corpus, encoding='utf-8')):
        if r.get('doi'):
            corpus_doi[norm_doi(r['doi'])] = r['record_id']
        corpus_title.setdefault(norm_title(r['title'])[:200], r['record_id'])
    titles_by_len = [(ct, set(ct.split()), rid) for ct, rid in corpus_title.items()]

    def in_corpus(doi, title):
        if doi and doi in corpus_doi:
            return corpus_doi[doi]
        t = norm_title(title)[:200]
        if t in corpus_title:
            return corpus_title[t]
        ws = set(t.split())
        for ct, cws, rid in titles_by_len:           # fuzzy: length + word-overlap prefilter
            if abs(len(ct) - len(t)) > 0.1 * max(len(t), 1):
                continue
            if len(ws & cws) < 0.7 * max(len(ws), 1):
                continue
            if sim(ct, t) >= 0.9:
                return rid
        return ''

    log_rev, cited_by, all_ids = [], {}, []
    for i, r in enumerate(reviews, 1):
        w, how = resolve_review(oa, r)
        refs = (w or {}).get('referenced_works') or []
        log_rev.append({'record_id': r['record_id'], 'doi': r['doi'], 'title': r['title'],
                        'openalex_id': (w or {}).get('id', ''), 'resolved_by': how,
                        'n_references': len(refs)})
        for ref in refs:
            k = ref.rsplit('/', 1)[-1]
            cited_by.setdefault(k, []).append(r['record_id'])
        print(f'[{i}/{len(reviews)}] {how:<18} refs={len(refs):>4}  {r["title"][:60]}', file=sys.stderr)
    oa.save()

    works = fetch_works(oa, list(cited_by))
    oa.save()

    refs_out = []
    for k, citing in cited_by.items():
        w = works.get(k)
        if not w:
            refs_out.append({'openalex_id': k, 'status': 'not-fetched', 'citing_reviews': ';'.join(citing),
                             'n_citing': len(citing)})
            continue
        doi = norm_doi(w.get('doi'))
        title = w.get('display_name') or ''
        ab = abstract_from_index(w.get('abstract_inverted_index'))
        src = ((w.get('primary_location') or {}).get('source') or {})
        row = {'openalex_id': k, 'doi': doi, 'title': title, 'year': w.get('publication_year'),
               'date': w.get('publication_date'), 'type': w.get('type'), 'language': w.get('language'),
               'venue': src.get('display_name', ''), 'source_type': src.get('type', ''),
               'authors': ' and '.join(first_last((x.get('author') or {}).get('display_name'))
                                       for x in (w.get('authorships') or [])),
               'has_abstract': 'y' if ab else 'n', 'citing_reviews': ';'.join(citing),
               'n_citing': len(citing), 'facet': '', 'corpus_record': '', 'status': '', 'abstract': ab}
        rs = rule_status(w)
        if rs != 'ok':
            row['status'] = rs
        else:
            rid = in_corpus(doi, title)
            if ab:
                st1, st2 = facets(title, ab)
                fac = '+'.join(x for x, y in (('ST1', st1), ('ST2', st2)) if y)
            else:
                a1, a2 = facets_title_only(title)
                fac = '+'.join(x for x, y in (('ST1-title', a1), ('ST2-title', a2)) if y)
            row['facet'] = fac or 'none'
            if rid:
                row['corpus_record'], row['status'] = rid, 'in-corpus'
            elif fac:
                row['status'] = 'candidate'
            else:
                row['status'] = 'no-facet-match'
        refs_out.append(row)

    fields = ['openalex_id', 'status', 'facet', 'corpus_record', 'doi', 'title', 'year', 'date', 'type',
              'language', 'venue', 'source_type', 'authors', 'has_abstract', 'n_citing', 'citing_reviews',
              'abstract']

    def write(name, rows, flds=fields):
        with open(os.path.join(a.out, name), 'w', newline='', encoding='utf-8') as f:
            wr = csv.DictWriter(f, fieldnames=flds, extrasaction='ignore')
            wr.writeheader(); wr.writerows(rows)

    write('snowball_reviews_resolved.csv', log_rev, list(log_rev[0].keys()))
    write('snowball_references.csv', refs_out)
    cand = sorted((r for r in refs_out if r.get('status') == 'candidate'), key=lambda r: -r['n_citing'])
    write('snowball_candidates.csv', cand)
    write('snowball_candidates_metadata_input.csv',
          [{'record_id': 'OPENALEX:' + r['openalex_id'], 'title': r['title'], 'year': r['year'],
            'doi': r['doi'], 'authors': r['authors'], 'journal': r['venue']} for r in cand],
          ['record_id', 'title', 'year', 'doi', 'authors', 'journal'])
    nomatch = [r for r in refs_out if r.get('status') == 'no-facet-match']
    sample = random.Random(SEED).sample(nomatch, min(SAMPLE_N, len(nomatch)))
    for r in sample:
        r['relevant_y_n'] = ''
        r['abstract_snippet'] = (r.get('abstract') or '')[:600]
    write('snowball_nomatch_sample50.csv', sample,
          ['openalex_id', 'relevant_y_n', 'title', 'year', 'venue', 'type', 'doi', 'n_citing', 'abstract_snippet'])

    from collections import Counter
    st = Counter(r.get('status') for r in refs_out)
    fac_ok = [r for r in refs_out if r.get('status') in ('in-corpus', 'candidate')]
    in_c = sum(1 for r in fac_ok if r['status'] == 'in-corpus' and r['facet'] != 'none')
    cnd = len(cand)
    res = sum(1 for r in log_rev if r['openalex_id'])
    lines = [
        f'run: {time.strftime("%Y-%m-%d %H:%M")}  seed {SEED}  window {DATE_FROM}..{DATE_TO}',
        f'reviews: {len(reviews)} input, {res} resolved in OpenAlex, '
        f'{sum(1 for r in log_rev if r["openalex_id"] and r["n_references"] == 0)} resolved without reference list',
        f'unique references: {len(cited_by)} ({len(works)} fetched)',
        'by status: ' + ', '.join(f'{k}={v}' for k, v in sorted(st.items(), key=lambda x: str(x[0]))),
        f'facet-matching references in window: {in_c + cnd}; already in corpus {in_c}; candidates {cnd}',
        f'recall proxy (facet-matching refs already in corpus): '
        f'{in_c / (in_c + cnd):.3f}' if in_c + cnd else 'recall proxy: n/a',
        f'in-corpus references without facet match (found by search anyway): '
        f'{sum(1 for r in refs_out if r.get("status") == "in-corpus" and r["facet"] == "none")}',
        f'no-facet-match references: {len(nomatch)}; random sample of {len(sample)} in snowball_nomatch_sample50.csv',
        f'OpenAlex requests: {oa.n}',
    ]
    open(os.path.join(a.out, 'snowball_summary.txt'), 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--build-input', metavar='DEDUP_CSV')
    p.add_argument('--ta-dir', help='ta_consolidation folder (with --build-input)')
    p.add_argument('--reviews', required=True)
    p.add_argument('--corpus')
    p.add_argument('--out')
    p.add_argument('--mailto')
    a = p.parse_args()
    if a.build_input:
        build_input(a.build_input, a.ta_dir, a.reviews)
    else:
        if not (a.corpus and a.out and a.mailto):
            p.error('--corpus, --out and --mailto are required for the search run')
        run(a)
