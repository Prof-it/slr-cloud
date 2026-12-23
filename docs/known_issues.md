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
