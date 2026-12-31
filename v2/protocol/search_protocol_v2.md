# Search Protocol v2 — Precision-Oriented Single-Database Search with Validated Recall

**Status: DRAFT. Register the frozen version (e.g. on OSF) before running the
final search.**

## 1. Design rationale

v1 retrieved 1,818 records and included 10, a precision of 0.6%. v2 does not
add databases. It improves precision through a facet structure derived from
codebook v2, and it demonstrates that recall is retained against an
independently built gold set. Coverage gaps of a single database are
mitigated by citation snowballing (Wohlin, 2014) and an OpenAlex cross-check;
neither adds a second full screening pile.

| Element | Choice |
|---|---|
| Primary source | EBSCO (EBSCO Research interface, IU licence). Record which collections are active on the search date. |
| Complementary | One round of backward and forward snowballing from the included set (OpenAlex API); OpenAlex search as a recall cross-check only |
| Fields | Title, abstract, author keywords, subject terms |
| Date window | 2020-01-01 to the search date (decision: TL). Enforced by the pipeline (rule `F-YEAR`), not by the database filter alone (v1 export contained 73 records outside the window). |
| Types | Journal articles and conference papers in English. Enforced by the pipeline (`F-RETRACT-TI`, `F-SUPPL`, `F-TYPE`, `F-PREPRINT-DOI`, `F-PREPRINT`, `F-LANG`) and by the screening criteria (peer review), **not** by EBSCO limiters (see below). |
| Database limiters | **Publication date only.** Decision TL, 2026-11-30, before the first pilot search, based on the indexing check (`search_iterations.csv`, runs CHK, CHK-F1, CHK-F2): with EBSCO's peer-reviewed, language and source-type limiters, gold-set recall fell from 13/14 to 5/14; dropping the peer-reviewed limiter restored only 9/14, because the language/source-type limiters still removed the IEEE conference records. Database limiters therefore remove relevant records without a log; their role is taken over by the logged pipeline rules and the screening criteria. |
| Hit counts | EBSCO shows a total (top of the result list, before its cross-collection deduplication) and a unique count (end of the list). Both are logged; the unique count equals the exported records and is reported in PRISMA as records identified, with a note on EBSCO's automatic deduplication. |
| Normative documents | Selected by rule, outside PRISMA (§6) |

## 2. Facets (derived from codebook v2)

**Facet A — multi-cloud context**
```
multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud"
OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*"
OR "multiple cloud provider*" OR "multiple cloud service provider*"
OR "heterogeneous cloud*" OR "hybrid multi-cloud"
```

**Facet B — governance object (D2–D6)**
```
governance OR compliance OR accountab* OR oversight                          (D2)
OR "policy enforcement" OR "policy as code" OR "policy-as-code"
OR "policy management" OR guardrail* OR "configuration drift"                  (D3)
OR "shared responsibilit*" OR "responsibility model" OR "key management"       (D4)
OR "security posture" OR CSPM OR "posture management" OR "security monitoring" (D5)
OR "identity federation" OR "federated identit*" OR "identity management"
OR "identity and access management" OR "single sign-on"                        (D6)
```
Deliberately excluded from B: bare `IAM`, `access control`, `security`,
`encryption`, `authentication`. Each pulls in large cryptography and
performance literatures. Whether this costs recall is tested in §4 (iteration
log variant V1b).

**Facet C — framework anchor (precision booster, variant V3 only)**
```
"ISO 27001" OR "ISO/IEC 27001" OR "NIST CSF" OR "Cybersecurity Framework"
OR "Cloud Controls Matrix" OR "CSA" OR framework* OR standard*
```

### 2a. Scope decision: second literature stream (decided: Option 2)

Several v1 includes are **not** multi-cloud studies; they are cloud security
**framework comparisons**: Hegde et al. 2023, Aljarrah et al. 2024, and
possibly Alouffi et al. 2021. (Aljarrah et al. 2024 has no cloud context and is
not eligible under Option 2; see §4.1 and `gold_set.csv` GS-04, 2026-11-30.) AlGhamdi et al. 2020 and Pöhn & Hillmann 2021
came from citation tracking and contain no multi-cloud terms. Facet A cannot
retrieve them. Choose one of:

- **Option 1 — single stream:** eligibility requires a multi-cloud or
  cross-provider focus (S ≥ S2). Framework-comparison papers are then cited
  as related work, not included. Gold-set entries GS-02/04/09/10 (and
  possibly GS-07) leave the recall denominator.
- **Option 2 — two streams:** Stream 1 = A AND B. Stream 2 = framework
  comparisons in a cloud context:
  ```
  cloud AND ("ISO 27001" OR "ISO/IEC 27001" OR "NIST CSF" OR "Cybersecurity Framework"
  OR "Cloud Controls Matrix" OR "security framework*" OR "governance framework*")
  AND (compar* OR mapping OR benchmark* OR "gap analysis" OR coverage)
  ```
  Both streams are screened together after deduplication; report recall per stream.

Option 2 matches the paper's cross-framework claim. Option 1 gives the
smaller screening set. Either is defensible if stated a priori.
**Decision (TL, SS; recorded in commit 3beaf78, Oct 2026): Option 2.** Framework comparisons in a cloud context are included without a multi-cloud focus, keeping the v1 scope and extending it. Recall is reported per stream.

## 3. Search-string variants for the pilot

The syntax shown is EBSCOhost classic (`TI`/`AB`/`SU`, proximity `Nn`).
**Verify each in the EBSCO Research interface before use** and record the
exact string as executed in the iteration log.

| Variant | Structure | Expected effect |
|---|---|---|
| V1 | (TI A OR AB A OR SU A) AND (TI B OR AB B OR SU B) | Baseline: plain conjunction |
| V1b | V1 with `"access control" OR IAM OR authentication` added to B | Recall check for the excluded terms |
| V2 | TI A AND (TI B OR AB B), plus AB (A N10 B) | Higher precision: proximity in abstract, or multi-cloud in title |
| V3 | V1 AND (TI C OR AB C) | Highest precision; risk to recall for papers that do not name frameworks |

## 4. Recall validation (quasi-gold standard)

1. **Build the gold set before running any variant** (`gold_set.csv`), independently of the search strings:
   - the 10 v1 includes;
   - relevant primary studies cited by the v1 SLRs (Diningrat et al. 2025; Alouffi et al. 2021; Ali et al. 2025), screened against the v2 eligibility criteria;
   - a manual check of 2–3 core venues (e.g. Journal of Cloud Computing, IEEE CLOUD, Computers & Security) for the date window.

   Target: 15–25 papers. Record the source of each entry.

   *As built (2026-11-30):* the v1 includes re-checked against the v2 criteria
   (6 of 10 eligible), candidates from the v1 SLRs' reference lists and targeted
   searches (round 1), and backward/forward citation chains of the accepted
   papers (round 2). Result: 13 papers in the recall denominator (ST1: 8, ST2: 5);
   every candidate and decision is recorded in `gold_set.csv`. Framework-comparison
   studies in a cloud context (ST2) proved scarce even after exhaustive citation
   chaining; this is reported as a finding.
   *Correction (TL, 2026-11-30, after the first pilot runs):* GS-04 (Aljarrah et al.
   2024, v1 STU-04) was removed from the denominator (14 → 13). Its title, abstract
   and subject terms contain no cloud reference, so it fails the T1 criteria that
   were in place before the pilot. The error was found while analysing why the
   pilot strings missed it; this is stated here because the trigger was a search
   result. The paper is cited as background (framework-comparison method) and the
   exclusion is listed among the differences from v1.
2. Run each variant and export the results. Then run `slr_pipeline.py recall` to obtain the gold-set recall.
3. **Acceptance:** pooled recall over both streams ≥ 0.90 (with the 13-paper
   gold set: at most one miss), reported separately for ST1 and ST2, with every
   missed paper analysed under step 5. *Decision TL, 2026-11-30, before the first
   pilot search:* a per-stream threshold of 0.90 is not meaningful with 5 ST2
   papers (one miss = 0.80), so the gate is applied to the pooled set. Among accepted variants, choose the one with the fewest records after deduplication and rule filtering. Report every variant's hits, recall and estimated precision in the iteration log.
4. **Precision estimate:** screen a random sample of 100 records of the chosen variant (or all, if fewer). Report the proportion included.
5. **Missed gold papers:** inspect each one and document why it was missed. If a missed paper reveals a missing synonym, add the synonym to the facets and re-run, logging the new iteration.

## 5. Pipeline (scripted, logged)

```
ingest    → normalise EBSCO/OpenAlex exports (CSV, RIS, BibTeX) to one schema
dedup     → DOI match, then normalised-title + year (±1) match; every pair logged
filter    → rule-based exclusions F-YEAR, F-TYPE, F-LANG, F-RETRACT; every exclusion logged
recall    → gold-set recall report
snowball  → OpenAlex backward/forward citations of the included set; dedup against screened set
export    → screening CSV (ASReview/Rayyan) + RIS
```

In PRISMA 2020, records removed by `filter` are reported as *"marked as
ineligible by automation tools"*, with counts per rule. Duplicate pairs are
archived so that the duplicate count can be reproduced.

## 6. Normative documents (Phase 2)

Selection rule: documents that (i) are named as a comparator, benchmark, or
coding basis in ≥2 included studies, or (ii) are cloud-specific security
governance guidance from a standards body or a recognised industry consortium.
Apply the rule after study inclusion and report the resulting list,
including documents considered and rejected (e.g. ISO/IEC 27017, CSA CCM,
NIST SP 800-53).

## 7. Screening

- **Title/abstract** (decision TL, 2026-11-30): three screeners, blind (Rayyan blind mode). Screener 1 screens all records. The second decision is split between screeners 2a and 2b, on two random halves of the records (seed 20261130). A screener who finishes their half continues with the other half; if time runs out, the original halves are the commitment. Every record thus receives at least two independent decisions; a record included by any screener goes to full text. Agreement is reported per screener pair (Cohen's κ). Calibration on 15–20 records outside the main set precedes screening. Screener 2b (co-author of v1) knows the v1 includes; under the any-include rule this can only add full-text candidates, not lose studies. Search date and cut-off: 30 Nov 2026. Before screening, Rayyan's duplicate detection is run once and each flagged pair is resolved by hand; the number of deletions is reported in PRISMA. *Revision (TL, 2026-12-15):* screener 2b screened all records; screener 1 stopped early for capacity reasons and screener 2a screens her remaining records, so every record keeps at least two independent decisions. Because screener 2b included 41 % of records, disagreements are adjudicated by TL after unblinding instead of going to full text automatically; TL checks a random sample of 40 inclusions. The change was made because of volume, before pairwise agreement was examined.
- **Full text:** two reviewers independently; disagreements are adjudicated and logged.
- **Eligibility criteria:** as v1 (`01_search/search_strategy.md`), with the date window updated and the indexing criterion replaced by "retrieved by the registered search or snowballing".

## 8. Iteration log

Record every executed string in `search_iterations.csv`, one row per run:
`run_id, date, interface, variant, exact_string, filters, hits, after_dedup,
after_rules, gold_found, gold_total, recall, notes`.

## 9. Amendment A1 (TL, 2026-12-26): research questions, full-text criteria, citation search

**Timing.** Written after title/abstract screening and adjudication were
complete and unblinded (analysis: `docs/known_issues.md` #22–#34), **before**
full-text batch 3 is screened, before any study is coded, and before any
result on the gaps exists. Title/abstract rules stay frozen; A1 applies from
full text on. Full-text decisions taken earlier are re-checked where the
boundary moved (known issue #33).

### 9.1 Research questions

The criteria below are derived from these questions (communicated to the team
in the guidance slides; v1 wording in the ETECOM 2026 paper).

- **RQ:** To what extent do established cloud security governance frameworks
  provide multi-cloud operationalisation of their generic governance
  provisions, and what systematic gaps emerge across heterogeneous providers?
- **SRQ1:** Which cross-provider security governance problems are reported
  in the recent multi-cloud literature?
- **SRQ2:** Which governance capabilities do the frameworks cover, and which of
  them are operationalised for multi-cloud?
- **SRQ3:** Which recurring gaps emerge between generic coverage and
  cross-provider operationalisation?
- **SRQ4 (new, descriptive):** Which approaches proposed in the literature
  address the identified gaps, and with what evidence? Answered from the
  coded M3 cells and their evidence basis E (codebook §8, outcome 3); no new
  extraction fields. Which approaches *should* enter a next-generation
  framework is discussed in the recommendations, on the basis of SRQ4.

Role of the literature: ST1 supplies the requirement side (SRQ1, SRQ4); ST2
supplies prior framework comparisons for triangulation of the framework
coding (SRQ2); reviews position the study and serve as a completeness check.

### 9.2 Full-text eligibility (P1–P8)

- **P1 Function test:** a paper is in scope if it addresses a *security
  governance function* (decide and oversee, define or enforce rules, allocate
  responsibility, check risk posture or security status, establish identity
  and trust), conceptually or implemented. A protection mechanism judged on
  performance is not a governance function. The test is the same for D2–D6.
- **P2 Streams:** included if **ST1 or ST2** applies; one suffices. ST1:
  at least two independent providers in substance (codebook S ≥ S2; hybrid
  alone is S1); naming providers is not required, multi-cloud as the subject
  counts, conceptual work included. ST2: the paper compares security frameworks or standards itself
  in a cloud context; multi-cloud not required. ST2 still requires a cloud
  context (GS-04 decision, §4.1).
- **P3 Security governance:** "governance" alone is too vague. Cost, FinOps,
  scheduling and generic IT governance are out of scope however much
  governance they contain (code `governance-but-not-security`).
- **P4 Source type:** "if in doubt, include" applies to content, never to
  evident news, product texts or unreviewed books.
- **P5 Codable evidence:** ST1 requires at least one passage that would be
  coded with M ≥ M2 on one of D2–D6 (codebook §4.2, §6); ST2 requires a
  comparison of at least two frameworks with a named criterion and a result
  per framework. Otherwise `no-codable-evidence`, after a term search.
- **P6 Labels:** inclusion requires at least one label `ST1-D2` … `ST1-D6`,
  `ST2 own framework comparison` or `REVIEW secondary study`. There is no
  `ST1-D1`: multi-cloud is the entry condition of ST1, measured by S and M.
- **P7 Reviews:** secondary studies on an ST1 or ST2 topic are included as
  `REVIEW`, reported separately in PRISMA, coded as a mini record (codebook
  §7b) and not counted by the gap rule.
- **P8 Books, chapters, theses, volumes:** conference papers in book series
  count as conference papers; other books and chapters only with documented
  peer review; theses are excluded; a whole proceedings volume is excluded as
  "not a single study".

Codes, labels and flags: `v2/screening/FULLTEXT_SCREENING.md`.

### 9.3 Citation search via review reference lists (completeness check)

`v2/pipeline/snowball_reviews.py`, run by TL on 2026-12-26: reference lists of
the reviews (by title) that at least one T/A screener judged in scope, fetched
from OpenAlex; pipeline rules applied (period, English, type, retraction);
deduplicated against all ingested records; the executed strings ST1-V1c and
ST2-c applied to title and abstract (title part only when OpenAlex has no
abstract; EBSCO subject terms are not available). References that match and
are not in the corpus go to full text (`citation-search`; PRISMA:
identification via other methods). A random sample of 50 non-matching
references (seed 20261226) is checked by TL for relevance to estimate
string-level misses. *Decision TL, 2026-12-26, after the sample:* the
non-matching references that contain a Facet A term (62) are screened
completely at title/abstract by two screeners (SS, TL), inclusions go to full
text; the other non-matching references are reported with the sample result.
TL had already judged three of the 62 in the sample; this is reported.
Screening codes for this set: the reasons of the full-text guide that can be
decided on title and abstract, and the labels; plus the label
`Need-full-text-to-judge` (TL, 2026-12-26), used only together with
*include* when the abstract is missing or too vague and the title does not
settle the decision either. It records why a record went to full text and is
reported with the agreement figures. The formal backward/forward snowballing of the included
set (§5) follows after full text.

### 9.4 Source-type audit

Agreed title/abstract exclusions whose reasons include a source-type reason
and whose record type is book, chapter or conference (13 records) are
re-assessed at full text under P8 (`audit-source-type`), because Crossref and
EBSCO type many peer-reviewed conference papers as book chapters.

### 9.5 Secondary descriptive analysis (pre-declared)

From the metadata of all records handled in the review (ingested,
deduplicated, screened, included) and without additional human effort:
publications per year, normalised by the total output per year where
available; topic and AI-related term trends by keyword (deterministic term
lists, no LLM classification); venue and publisher concentration; share of grey
literature and of questionable venues; inclusion rate per year. Interpreted
only within the retrieved corpus (the search facets shape it); 2026 is a
partial year (cut-off 30 Nov 2026).

### 9.6 Automated search aid for second reviewers (TL, 2026-12-30)

Second reviewers may use an automated keyword summary per record and
colour-highlighted PDF copies (`v2/pipeline/ft_evidence.py`): deterministic term
matching (term lists of codebook §6, provider names, framework names,
protection and review cues), page numbers and short snippets. No language model
is used and no eligibility suggestion is shown; earlier screeners' decisions
are removed from the second reviewer's import. The aid is reported as a
screening tool in the methods section.

