#!/usr/bin/env python3
"""Check bibliographic metadata of screening records against Crossref.

Input: CSV with columns record_id, title, year, doi, authors, journal
(authors separated by " and ", as in Rayyan exports).
Output: CSV with one row per record and flag columns; a summary is printed.

For records with a DOI, the DOI is looked up directly. For records without a
DOI, a bibliographic title search proposes the best match (never applied
automatically). Retractions and other editorial notices are reported from
Crossref's "updated-by" field.

Standard library only. Run from a machine with normal internet access, e.g.:

  python3 v2/pipeline/verify_metadata.py \
      --in  v2/runs/2026-11-30_EBSCO_FINAL/ta_consolidation/ft_batch1_metadata_input.csv \
      --out v2/runs/2026-11-30_EBSCO_FINAL/ta_consolidation/ft_batch1_metadata_check.csv \
      --mailto tianxiang.lu@iu.org
"""
import argparse
import csv
import difflib
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.crossref.org"


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9 ]", " ", s.lower()).split()


def sim(a, b):
    return difflib.SequenceMatcher(None, " ".join(norm(a)), " ".join(norm(b))).ratio()


def clean_doi(doi):
    doi = urllib.parse.unquote((doi or "").strip())  # known issue #16
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", doi, flags=re.I)
    return doi.strip().lower()


def get(url, mailto, retries=3):
    req = urllib.request.Request(url, headers={
        "User-Agent": f"slr-cloud-metadata-check/1.0 (mailto:{mailto})"})
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code == 429 or e.code >= 500:
                time.sleep(2 ** attempt * 2)
                continue
            raise
        except urllib.error.URLError:
            time.sleep(2 ** attempt * 2)
    return "error"


def cr_year(msg):
    years = []
    for k in ("published-print", "published-online", "issued", "published"):
        parts = (msg.get(k) or {}).get("date-parts") or [[None]]
        if parts and parts[0] and parts[0][0]:
            years.append(int(parts[0][0]))
    return min(years) if years else None


def cr_surnames(msg):
    return [norm(a.get("family", ""))[-1] for a in msg.get("author", []) if norm(a.get("family", ""))]


def our_surnames(authors):
    out = []
    for a in (authors or "").split(" and "):
        a = a.strip()
        if not a:
            continue
        surname = a.split(",")[0] if "," in a else a.split()[-1]
        toks = norm(surname)
        if toks:
            out.append(toks[-1])
    return out


def notices(msg):
    out = []
    for u in msg.get("updated-by", []) or []:
        t = (u.get("type") or "").lower()
        if t:
            out.append(f"{t}:{u.get('DOI', '')}")
    return "; ".join(out)


def check(row, msg):
    title = (msg.get("title") or [""])[0]
    venue = (msg.get("container-title") or [""])[0]
    y = cr_year(msg)
    ours_y = int(row["year"]) if (row.get("year") or "").strip().isdigit() else None
    cr_auth, our_auth = cr_surnames(msg), our_surnames(row.get("authors"))
    t_sim = sim(row["title"], title)
    v_sim = sim(row.get("journal", ""), venue) if row.get("journal") and venue else None
    flags = []
    if t_sim < 0.85:
        flags.append("title")
    if ours_y and y and ours_y != y:
        flags.append("year")
    if our_auth and cr_auth and our_auth[0] != cr_auth[0]:
        flags.append("first-author")
    if cr_auth and len(our_auth) < len(cr_auth):
        flags.append("authors-incomplete")
    if v_sim is not None and v_sim < 0.6:
        flags.append("venue")
    n = notices(msg)
    if n:
        flags.append("notice")
    return {
        "cr_title": title, "title_sim": f"{t_sim:.2f}",
        "cr_year": y or "", "cr_venue": venue,
        "venue_sim": "" if v_sim is None else f"{v_sim:.2f}",
        "cr_authors_n": len(cr_auth), "our_authors_n": len(our_auth),
        "cr_type": msg.get("type", ""), "cr_notices": n,
        "flags": ",".join(flags) or "ok",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mailto", required=True, help="contact e-mail for Crossref's polite pool")
    ap.add_argument("--sleep", type=float, default=0.2)
    a = ap.parse_args()

    rows = list(csv.DictReader(open(a.inp, encoding="utf-8")))
    cols = ["record_id", "doi", "lookup", "flags", "title", "cr_title", "title_sim",
            "year", "cr_year", "journal", "cr_venue", "venue_sim", "our_authors_n",
            "cr_authors_n", "cr_type", "cr_notices", "suggested_doi"]
    out = []
    for i, row in enumerate(rows, 1):
        rec = {k: row.get(k, "") for k in ("record_id", "title", "year", "journal")}
        doi = clean_doi(row.get("doi"))
        rec["doi"] = doi
        rec["suggested_doi"] = ""
        if doi:
            res = get(f"{API}/works/{urllib.parse.quote(doi)}", a.mailto)
            if res == "error":
                rec.update(lookup="network-error", flags="unchecked")
            elif res is None:
                rec.update(lookup="doi-not-in-crossref", flags="doi")
            else:
                rec.update(lookup="doi", **check(row, res["message"]))
        else:
            q = urllib.parse.urlencode({"query.bibliographic": row["title"], "rows": 1})
            res = get(f"{API}/works?{q}", a.mailto)
            items = [] if res in (None, "error") else res["message"].get("items", [])
            if res == "error":
                rec.update(lookup="network-error", flags="unchecked")
            elif items and sim(row["title"], (items[0].get("title") or [""])[0]) >= 0.9:
                rec.update(lookup="title-search", **check(row, items[0]))
                rec["suggested_doi"] = items[0].get("DOI", "")
                rec["flags"] = ("no-doi," + rec["flags"]).replace(",ok", "")
            else:
                rec.update(lookup="title-search", flags="no-doi,no-match")
        out.append(rec)
        print(f"[{i}/{len(rows)}] {rec['record_id']}: {rec['flags']}", file=sys.stderr)
        time.sleep(a.sleep)

    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(out)

    from collections import Counter
    c = Counter(fl for r in out for fl in r["flags"].split(","))
    print("\nSummary:", dict(c.most_common()))
    print("Written:", a.out)


if __name__ == "__main__":
    main()
