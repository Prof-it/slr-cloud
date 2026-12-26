# Known Issues and Gaps in the v1 Evidence Record

This file documents, without retroactive repair, where the archived v1 evidence
(ETECOM 2026 paper) is incomplete or inconsistent. Items marked **[v2]** are to
be resolved in the journal extension, not by editing v1 records.

## Search (01_search)

1. **Raw EBSCO export not archived.** The search log reports 996 EBSCO hits;
   the archived export (`exports/search_results_by_database_2026-04.xlsx`,
   sheet `EBSCO`) holds 777 records, i.e. the state after EBSCO-internal
   deduplication. *Clarified 2026-11-30:* EBSCO shows the total before its
   cross-collection deduplication at the top of the list and the unique count
   only at the end; 996 is the former, 777 the latter, so the export is complete
   for what EBSCO delivers. Separately, the v1 EBSCO search used the
   peer-reviewed limiter, which removes most conference papers (v2 CHK runs,
   `v2/protocol/search_iterations.csv`): 736 of the 777 records are journal
   articles. `exports/ebsco_export_partial_18records.bib` is a partial
   BibTeX export only.
2. **Date filter.** 73 of the 777 archived EBSCO records carry 2026 publication
   dates, although the search was restricted to 2020-2025. None of the 16
   full-text candidates is affected (all 2020-2025).
3. **Duplicate attribution not reproducible.** 219 duplicates were removed
   (1,818 -> 1,599). EBSCO indexes IEEE Xplore (`edseee`), Springer and other
   publisher content; an approximate normalised-title match finds overlaps of
   EBSCO with SpringerLink (~83), IEEE Xplore (~21), ScienceDirect (~6) and
   ACM DL (~5). In addition, the v2 pipeline finds 122 exact title+year
   duplicates *within* the archived 777-record EBSCO export, so that export is
   not fully deduplicated either. A statement that all duplicates were
   EBSCO-internal (used in an early journal draft) is therefore not supported. **[v2]** Deduplicate
   across all exports by DOI/title with a logged script.
4. **Reported vs. executed query.** ETECOM Sec. III-A reports a simplified
   conceptual Boolean structure; the executed strings (search_history.xlsx)
   additionally contain "multi cloud", "security framework", "risk posture"
   and "information security".

## Screening (02_screening)

5. **No record-level title/abstract log.** Only aggregate counts exist for the
   1,583 title/abstract exclusions. Full-text decisions (16 records) are
   archived. Single reviewer (SS) throughout.
6. **Eligibility criterion vs. databases.** The indexing criterion names four
   databases (IEEE Xplore, ACM DL, SpringerLink, ScienceDirect) while EBSCO
   HOST was searched as a fifth.

## Quality assessment (04_quality_assessment)

7. **Item scores not archived.** The rubric is documented; per-study scores
   are not. **[v2]** Re-score independently.

## Coding (03_coding)

8. **Single coder, no inter-rater reliability.** As stated in the ETECOM
   paper (Sec. VI). Test-retest re-coding of three papers was reported but its
   record is not archived.
9. **Cell-level rating.** 84 rows = 14 sources x 6 dimensions, one exemplar
   segment per cell.
10. **Revisions at publication.** NIST SP 800-210 D1, D4, D5 were re-rated
    during ETECOM author review (`coverage_published_etecom2026`,
    `revision_note`); supporting segments for the revised ratings were not
    recorded.
11. **Code/coverage inconsistencies** are itemised in
    `03_coding/audit_v1_flags.csv` (A01-A17). **[v2]** Replace Yes/Partial/No
    with separate generic-coverage (G1-G3) and multi-cloud operationalisation
    (M1-M3) ratings with deterministic decision rules, and code independently
    with at least two coders.

## Synthesis (05_synthesis)

12. **Gap-to-evidence links are source-level.** Published Table V cites
    sources per gap instance; `candidate_evidence_cells` derives the linked
    cells, but no segment-level justification per gap instance exists.
13. **CPCG-2 evidence conflict** between the v1 workbook and published Table V
    (see `governance_gap_taxonomy.xlsx`).

## Included studies (06_included_studies)

14. **Full-text PDFs.** Only the two IEEE Access papers (CC BY 4.0) may be
    redistributed. The other eight publisher PDFs are excluded via
    `.gitignore`. They were removed from the index and from the entire git
    history (`git filter-repo`, 2026-11-26) before the repository was made
    public; retrieve them via the DOIs in `06_included_studies/included_studies.csv`.

## 15. Dedup keeps the arXiv record over the published version (fixed, 2026-11-30)
`cmd_dedup` keeps the "best-described" record of a duplicate group. In the pilot union
(ST1-V1c + ST2-c), 4 groups kept an arXiv record although an IEEE Xplore, Springer or
OpenAIRE record was merged into it. `F-PREPRINT` keeps these groups for screening, but the
screening file then shows arXiv metadata (venue, type). Fix: prefer publisher records in
`_quality` before the final run is exported.
Fixed: `_quality` now ranks records from repository sources (`edsarx`, `edsbas`, `edsoai`)
last. Final run `2026-11-30_EBSCO_FINAL`: no arXiv record survives. After the Rayyan duplicate check (2026-12-01: retractions, supplementary files and preprint-server copies added as rules), 1705 records uploaded; 12 duplicates removed in Rayyan (17 pairs checked, 5 not duplicates), 1693 records screened.

## 16. URL-encoded DOIs not matched in dedup (fixed for later runs, 2026-12-01)
`norm_doi` did not decode `%2f`, so `10.1155/2022%2f2600712` (BASE) and
`10.1155/2022/2600712` (OpenAIRE) were not merged. One such record in the final
screening set; resolved in Rayyan and logged in `v2/screening/rayyan_duplicate_log.csv`.
`norm_doi` now URL-decodes. The final run is not re-run, so its counts match the
uploaded Rayyan set; the fix applies to later runs (OpenAlex cross-check, snowballing).

## 17. Wrong DOI in an EBSCO record (data-quality finding, 2026-12-01)
EBSCO record `194275597` ("A Lifecycle Governance Control Plane for Securing AI
Workloads in Multi-Cloud Environments", J. Business and Management Studies 8(7))
carries DOI `10.32996/jbms.2026.8.7.5`, which Crossref registers for a different
article in the same issue (Yakimov, FMCG leadership, pp. 71-84). The correct DOI
is `.6` (pp. 85-92), as in the OpenAIRE record. Resolved in Rayyan (record with
`.6` kept) and logged in `v2/screening/rayyan_duplicate_log.csv`. Consequence:
DOIs from EBSCO are not checked against Crossref; for included studies, verify
the DOI before citing (Task W).

## 18. Wrong publication year in a BASE record (data-quality finding, 2026-12-01)
BASE record `edsbas.18F536D2` ("SOC for Cybersecurity & SOC 2 for Service
Organizations – An empirical study on industry's perspective", Makhija, DOI
`10.62458/jafess.160224.6(2)19-29`) is dated 2025, but its own source field gives
J. Accounting, Finance, Economics, and Social Sciences, Vol. 6 No. 2 (2021),
pp. 19-29: 2025 is the harvest date. Kept in Rayyan over the 2021 copy without
DOI (logged in `v2/screening/rayyan_duplicate_log.csv`). Cite as 2021.
Consequence: BASE years can be harvest years; for included studies, verify the
year with the DOI record before coding and citing (Task W), together with #17.

## 19. Incomplete author list in Zenodo/BASE metadata (data-quality finding, 2026-12-01)
`zenodo.16721834` (CloudX-DefNet, Mazedan Computer Engineering Transactions 6(2),
2025) names two authors on the article itself (Lodha & Rokade), but the deposit
metadata harvested by BASE lists only the depositor. Any tool that reads metadata
alone (EBSCO, Rayyan, the pipeline) loses the second author. Consequence, together
with #17 and #18: for included studies, take DOI, year **and authors** from the
article or the publisher record, not from repository metadata (Task W).

## 20. Title and abstract do not match (data-quality finding, 2026-12-14)
Record `EBSCO:edsbas.E5E340CC` (Rayyan key 798172589; Li & Li, J. Computational
Methods in Sciences and Engineering, 2025, DOI `10.1177/14727978251318994`):
the title is about dynamic management of business-administration teaching
resources in cloud computing, but the abstract describes a railway train-control
(ZC) system with SIL4 safety and blockchain. Flagged by S2b in
`v2/screening/2026-11-30_EBSCO_FINAL_S2b_notes.md`. Decision (TL): **exclude**
at title/abstract (reason `other`: incoherent record, no multi-cloud governance
content either way). Not checked whether the mismatch is in the article itself
or only in the BASE metadata.

## 21. Metadata errors reach screening unchecked (lesson for later runs, 2026-12-23)

A Crossref check of the 184 full-text records of batch 1
(`v2/pipeline/verify_metadata.py`, run 2026-12-23) found no retractions, but:
25 records whose only DOI is a Zenodo deposit (`10.5281`, peer review not
guaranteed); one SSRN preprint that passed `F-PREPRINT-DOI` because the record
had no DOI; two records with a wrong year (BASE harvest year, issue #18; one
published 2015); one full text not in English although the metadata were. All
of these could have been flagged before title/abstract screening.
In this run they are handled at full text (guide steps 2–3: source and year
check) and in the conflict resolution. **For later runs:** run
`verify_metadata.py` before the export to Rayyan; write its findings into the
RIS as keywords (`flag-zenodo`, `flag-preprint`, `flag-year`, `flag-no-doi`)
so screeners see them; add preprint DOIs found by the title search to the
filter input. Zenodo is flagged, not filtered, because it also hosts copies of
peer-reviewed articles.

## Title/abstract screening and adjudication (v2, analysis of 2026-12-26)

Source: TL's adjudication of 307 T/A conflicts (export 2026-12-26_01-14-19;
resolution log `ta_adjudication_TL_resolution.csv`, local). Screeners are not
named here; the key is kept locally by TL. **Limits:** only conflicts are
visible (records on which two screeners agreed are not), and TL's decision is
the reference, not a ground truth. The figures below are patterns, not error
rates. T/A rules stay frozen; the fixes apply from full text on (protocol
§9, amendment A1).

## 22. ST2 exception missing from the written exclusion list (guidance, fixed 2026-12-26)

The onboarding slides state that `not-multicloud` means "single provider
**and** no framework comparison" and that a framework comparison must not be
excluded for being single-cloud. The README criteria and the full-text guide
list `not-multicloud` ("single cloud only") without that exception. Of the
records TL included as ST2, 17 had been excluded as `not-multicloud`, 15 of
them by three part B screeners. **Root cause:** inconsistent documentation plus
a briefing point not applied. **Fix:** reason replaced by
`not-multicloud-and-no-framework-comparison` (one provider, or cloud in
general) and `not-about-cloud` (no cloud context); inclusion rule states that
ST1 **or** ST2 suffices, and that multi-cloud as the subject counts without
named providers.

## 23. Governance versus protection undefined for implementation papers (guidance, fixed 2026-12-26)

Of the records TL included as ST1, 37 had been excluded as `no-governance`
and/or `technical-only`, mostly by two part B screeners: papers that implement
monitoring, policy enforcement or identity federation across providers. The
criteria list these topics as governance, while `technical-only` ("purely
technical contribution without a governance element") does not say where an
implemented mechanism stops being governance. TL's adjudication advice was not
consistent on such records either. **Fix:** one function test for all five
topics (governance function across providers vs. protection mechanism judged
on performance), the 2×2 rule security × governance, and the codes
`security-protection-mechanism-only`, `governance-but-not-security`,
`neither-security-nor-governance`; the same boundary is written into codebook
v2.4 §3 so that protection content of included papers is not coded.

## 24. "Governance" without "security"; ad hoc codes (guidance, fixed 2026-12-26)

The inclusion criterion says *security* governance; the exclusion code was
only `no-governance`. TL used an ad hoc code `no-security-governance` 21 times
(cost, FinOps and generic IT governance papers) and `wrong publication type`
once. **Fix:** `governance-but-not-security` as an official code; the ad hoc
codes are mapped at consolidation. *Addendum 2026-12-26 (full-text export
of batches 1–2):* ad hoc codes also appear at full text ("not-downloadable",
"wrong publication type", by TL) and R1 gave two reasons at once on 22
exclusions. Rayyan cannot rename reasons. **Fix:** from batch 2 R2 and batch 3 on,
each screening round runs in a new Rayyan review that contains only the new
codes; decisions made with the old codes are mapped automatically at
consolidation, without any action by the screeners. **Lesson:** set up each
review with the official codes only, so that nothing else can be chosen.

## 25. Source-type criterion not applied ("if in doubt" read too broadly)

One screener included 23 records that TL excluded as `not-peer-reviewed`,
almost all trade press and press releases. The criterion is stated clearly;
"if in doubt, include" was applied to the source type, where it was meant for
the content. **Fix:** briefing; codes `news-tutorial-or-product-text` and
`preprint-no-peer-reviewed-version-found`; RIS flags
`flag-news-or-trade-item-check-if-research` etc.

## 26. Multi-cloud condition not applied (keyword matching on a topic)

Two screeners included many records that TL excluded as `not-multicloud` (31
and 33): generic cloud papers, or papers on one governance topic (e.g.
federated identity management) where multi-cloud appears only in the
motivation. **Fix:** briefing ("multi-cloud in the motivation only is not
ST1"); labels `ST1-D2` … `ST1-D6` force the reviewer to name the topic *and*
the cross-provider content.

## 27. Rayyan default reasons used at title/abstract

One screener used Rayyan's default reason "wrong study design" (11 records
that TL included). The T/A instructions did not say that default reasons are
not used; only the full-text guide did. Mapped at consolidation
(README rule 6).

## 28. Abbreviated reason codes are ambiguous without their definition (root cause of #22–#26)

Screeners see the code, not its definition. `technical-only`,
`no-governance` and `not-multicloud` each allow a reading that contradicts the
criteria. **Fix (full text, for every decision from 2026-12-26 on):** self-explanatory codes and labels
(full-text guide, "Codes"); old codes are mapped automatically. Old
`technical-only` and `no-governance` decisions do not map one-to-one, because
the boundary moved; see #33.

## 29. Broad *maybe* by TL inflates SS–TL disagreement

In the 72 open SS–TL records, 34 were TL's *maybe* against SS's exclude; 41
of the 72 ended as consensus exclusions. This lowers SS–TL κ without being a
guidance error. Reported with the agreement statistics.

## 30. Full-text reason "Others / not found" (batch 2)

R1 excluded 13 batch-2 records with "Others" and the note "not found" instead
of `not-retrieved`. Mapped at consolidation. A check of the 13 (2026-12-26)
found two open-access articles (MDPI *Electronics*, *Scientific Reports*) and
six Springer titles available through the IU library; one was a Zenodo-only
deposit (a preprint, not "not found") and two were trade-magazine items. The
eight obtainable records are retrieved and screened again by R1. **Fix:** the
full-text guide now defines the minimum retrieval effort before
`full-text-not-obtainable`: DOI link, publisher page, IU library, Google
Scholar, and interlibrary loan via TL.

## 31. Protocol v2 did not state the research questions

The criteria were not traceable to the RQ, which made #23 and #24 hard to
decide consistently. **Fix:** protocol amendment A1 states RQ and SRQ1–SRQ4
and links each criterion to them.

## 32. Literature reviews and books treated like primary studies

Reviews (which compare other papers) and studies that compare framework
documents themselves were both labelled ST2, and reviews would have entered
the gap rule as independent studies, counting the same evidence twice.
Separately, Crossref types many peer-reviewed conference papers as
`book-chapter` (LNCS, LNNS, CCIS …), so "book" alone is not a reason to
exclude. **Fix:** label `REVIEW` (mini record, no G/M cells, not counted by the
gap rule; codebook v2.4); rule P8 for books, chapters, theses and whole
proceedings volumes; source-type flags in the RIS; an audit of the 13 agreed
T/A exclusions with a source-type reason and a book/chapter/conference type,
re-assessed in `ft-batch-3` (`audit-source-type`).

## 33. Full-text decisions taken before the new boundary

Batch 1 (R1 and the first R2 portions) and batch 2 (R1) were screened with the
old codes; R1 excluded 91 records with `technical-only`, `no-governance` or
`not-multicloud`. Every record gets an independent R2 decision, and R2
decides under the new rules from 2026-12-26 on; a false exclusion by one
reviewer therefore surfaces as a conflict and goes to consensus. **Re-checked
(decision TL, 2026-12-26):** only records that R1 *and* R2 both excluded with
one of these three old codes, i.e. R2 decisions taken before the update;
TL re-checks them as adjudicator during consolidation, so the screeners have
no extra work. A blanket re-check of all 91 R1 exclusions was dropped as
redundant. Lesson: fix the
code definitions against the RQ before the first screening round, and test
them on cases at calibration.

## 34. Recall of the database search against review reference lists (finding, 2026-12-26)

`v2/pipeline/snowball_reviews.py` fetched the reference lists of 55 reviews
that at least one T/A screener had judged in scope (54 resolved in OpenAlex,
1,817 unique references). After the pipeline rules (period, language, type,
retraction) and the executed search strings applied to title and abstract, 63
references matched; 36 of them were already in the corpus (0.57). By
publisher (descriptive, post hoc grouping by DOI prefix: IEEE, Springer,
Elsevier, ACM, MDPI, Wiley, Taylor & Francis, Hindawi, Frontiers, BMC,
SciTePress), 28 of 30 were in the corpus (0.93); the two misses are SciTePress
conference papers. The other 25 are mostly in low-tier open-access journals
that EBSCO does not index. All 27 misses go to full text as `citation-search`
(PRISMA: identification via other methods). A random sample of 50 of the 861
references that did not match the strings was checked by TL for relevance
(seed 20261226): three were first marked relevant, none remained relevant
under the full-text rules (P1–P3), i.e. 0/50 (95 % CI 0–7 %). Of the 861,
62 contain a multi-cloud term but none of the governance terms of facet B,
which is where the string is weakest; these 62 are screened completely at
title/abstract by SS and TL (`ta_citation_search_rayyan.ris`,
`v2/pipeline/build_ta_citation_search.py`), and their inclusions go to full
text. The remaining 799 references contain no multi-cloud term and are not
screened; the sample result is reported as a limitation.
