#!/usr/bin/env python3
"""Title/abstract import for the citation-search references that contain a
multi-cloud term (Facet A) but no governance term of the executed string
(protocol §9.3, decision TL 2026-12-26: screened by two screeners, SS and TL).

Usage:
  python3 build_ta_citation_search.py --snowball DIR --out FILE.ris
"""
import argparse, csv, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import snowball_reviews as s  # same facet definitions as the search run

OA_TY = {'article': 'JOUR', 'review': 'JOUR', 'conference-paper': 'CONF',
         'proceedings-article': 'CONF', 'book-chapter': 'CHAP', 'book': 'BOOK'}

ap = argparse.ArgumentParser()
ap.add_argument('--snowball', required=True)
ap.add_argument('--out', required=True)
a = ap.parse_args()

rev = {r['record_id']: r['title'] for r in
       csv.DictReader(open(os.path.join(a.snowball, 'snowball_reviews_resolved.csv'), encoding='utf-8'))}
refs = [r for r in csv.DictReader(open(os.path.join(a.snowball, 'snowball_references.csv'), encoding='utf-8'))
        if r['status'] == 'no-facet-match'
        and (s.RX_A.search(r['title'] or '') or s.RX_A.search(r['abstract'] or ''))]

out = []
for r in refs:
    ty = OA_TY.get(r['type'], 'GEN')
    cites = r['citing_reviews'].split(';')
    hdr = (f'[ta-citation-search | cited by {len(cites)} review(s) in our corpus; contains a multi-cloud '
           f'term but none of the governance terms of the search string] Cited by: '
           + ' / '.join(rev.get(c, c)[:90] for c in cites) + '.')
    if r['has_abstract'] != 'y':
        hdr += ' [No abstract in OpenAlex: decide from the title, include if in doubt.]'
    lines = [f'TY  - {ty}', f'TI  - {r["title"]}']
    lines += [f'AU  - {x.strip()}' for x in r['authors'].split(' and ') if x.strip()]
    for tag, v in (('PY', r['year']), ('JO', r['venue']), ('DO', r['doi']),
                   ('UR', 'https://openalex.org/' + r['openalex_id'])):
        if v:
            lines.append(f'{tag}  - {v}')
    lines.append(f'AB  - {hdr} ---- {r["abstract"]}')
    lines += ['KW  - ta-citation-search', 'KW  - facet-a-only']
    lines.append(f'N1  - record_id: OPENALEX:{r["openalex_id"]}')
    lines.append('ER  - ')
    out.append('\n'.join(lines))

open(a.out, 'w', encoding='utf-8').write('\n\n'.join(out) + '\n')
print(f'{len(out)} records written to {a.out} '
      f'({sum(1 for r in refs if r["has_abstract"] != "y")} without abstract)')
