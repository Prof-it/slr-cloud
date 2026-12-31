# Multi-Cloud Governance Review — Journal Extension (v2): Working Instructions

This folder holds everything needed to run the **second, extended round** of
our systematic literature review on cybersecurity governance in multi-cloud
environments. The first round was published at ETECOM 2026; its evidence is in
the top-level folders of this repository and **must not be changed**.

You will find your tasks below by role. Read sections 1–3 first. Then go to
the section for your role. Each task names the exact files to read, the
commands to run and the files to deliver.

**Project lead and contact for all questions:** Prof. Dr. Tianxiang Lu,
IU International University of Applied Sciences — tianxiang.lu@iu.org.
If something in these instructions is unclear or does not work, stop and
ask. Do not improvise around the protocol.

---

## 0. Project plan

The order of the steps is fixed; the dates are targets and may move. If a
gate fails, everything after it moves. Owners: **TL** lead, **SS** Sahel,
**SHK** student assistant.

```mermaid
flowchart LR
  P["1 Prepare ✓<br/>SS: gold set<br/>TL: protocol"]
  S["2 Search ✓ 30 Nov<br/>TL: final run<br/>1693 records"]
  T["3 Screen, blind<br/>SHK: all records<br/>TL + SS: random halves"]
  F["4 Full text<br/>SHK + SS"]
  C["5 Code<br/>SHK + SS"]
  W["6 Write + submit<br/>TL: draft<br/>SS: approve"]
  G1{"recall ≥ 0.90<br/>✓ 12/13"}
  G2{"included<br/>set final"}
  G3{"α ≥ 0.667"}
  X["TL in parallel: codebook freeze,<br/>Intro / Methods draft, authorship"]
  P --> S --> G1 --> T --> F --> G2 --> C --> G3 --> W
  X -.-> C
  X -.-> W
  classDef done fill:#EEF1F4,stroke:#9AA5B1,color:#4A5568
  classDef now stroke:#1F7A6E,stroke-width:3px
  class P,S,G1 done
  class T now
```

| Step | What | Who | Hours (≈20 sources) | Needs | Target |
|---|---|---|---|---|---|
| 1 | Gold set (Task G) | SS | 5 | — | 28 Nov |
| 1 | Decide open protocol points; freeze and register protocol | TL | 2 | — | 28 Nov |
| 2 | Pilot variants, recall per stream; final run, pipeline, snowballing (Tasks S, P) | TL | 4 | 1 | 2 Dec |
| — | **Gate 1:** pooled recall ≥ 0.90 over both streams (≤ 1 miss of 13), reported per stream, else add synonym/database and rerun step 2 | TL | — | 2 | 2 Dec |
| 3 | Title/abstract screening, blind (Task T1): S1 all records; S2a/S2b on random halves, max ≈2 h/day | SHK; TL, SS | ≈12; ≈6 each | Gate 1 | mid-Dec |
| 4 | Full-text eligibility + quality, independently (Task F) | SS, TL | by count | 3 | after consolidation |
| — | **Gate 2:** included set final by 11 Dec, else submit in January | TL | — | 4 | 11 Dec |
| 5 | Freeze codebook v2.0 (TL); coding forms for the 3 principal frameworks (`v2/coding/forms/`) | TL | 1 | — | 15 Dec |
| 5 | Joint calibration on BSI C5 (30 min; SS asynchronously if absent) | TL, SHK, SS | 1 | freeze | 15 Dec |
| 5 | Codebook review → v2.1 (SS) | SS | 2 | — | Dec |
| 5 | Code the 3 principal frameworks independently, own schedule (Task C) | SHK, SS | ≈5 each | calibration | mid-Jan |
| 5 | Code study cells (split design, Task C) | SHK, SS | by count | Gate 2 | Jan |
| — | **Gate 3:** α ≥ 0.667, else revise rules once and recode a sample | TL | — | 5 | 20 Dec |
| 5 | Adjudication, gap rule, tables, figures; LLM pass (Task L) | TL | 6 | Gate 3 | 22 Dec |
| 6 | Intro, Related Work, Methods (start now) | TL | — | 1 | 20 Dec |
| 6 | Results, Discussion; cover letter, Zenodo, purge PDFs | TL | — | 5 | 28 Dec |
| 6 | Approve final manuscript | SS | 1 | 6 | 30 Dec |
| 6 | Submit to JCC | TL | — | all | 31 Dec |

Expected totals (revised 2026-12-15): **SHK** = screening done so far (ended 15 Dec) + ≈ 11 h coding from 15 Dec, no full-text review; **SS** = full screening (done) + codebook review, framework coding, full-text review and study-cell coding. Hours
for screening and coding scale with the record and source counts: about
20–30 s per title/abstract and 8–10 min per coded cell. If more than 25
sources are included, the double-coded share drops from 30 % to 25 %
(codebook §9) so that the hours stay the same.

## 1. Roles

| Role | Who | Tasks in this README |
|---|---|---|
| **Lead (TL)** | Prof. Dr. Tianxiang Lu | First and corresponding author. Owns the protocol and codebook; decides open questions; approves the gold set; runs the searches and the pipeline (Tasks S, P); screens as **S2a** on random half `split-1` and completes SHK's unscreened records (Task T1); reviewer **R2** in Task F; issues coding forms and term counts; **adjudicates** screening and coding disagreements (does not code); full-text disagreements are resolved by consensus with R1 |
| **Co-author (SS)** | Sahel Sabazadeh | Task G (gold set), Task T1 as screener **S2b** (completed both halves), codebook review, Task F as reviewer **R1**, Task C as coder **C2**, approval of the final manuscript |
| **SHK-A** | Student assistant A | Task T1 as screener **S1** (until 15 Dec), Task C as coder **C1**: third framework coder (calibration, principal frameworks, robustness check), if capacity before 11 Jan 2027 (v2.3) |
| **Volunteer (WA)** | WA (name in the acknowledgements) | Task C as coder **C3**: second framework coder from 16 Dec 2026 (v2.1); acknowledgement only |
| **Volunteers (part B)** | DN, LG, NA (names in the acknowledgements) | Task T1 part B screeners (sub-b, sub-c, sub-a); DN and LG also R2 in Task F from 21 Dec 2026; NA also Task C as coder **C4** (calibration, principal frameworks, robustness check) from 22 Dec 2026; acknowledgement only |

**Coders and adjudication.** WA (C3) and SS (C2) code independently and
blind to each other (SHK-A as C1 optionally as a third coder); coding files go
to TL by email, never into this repository, until double coding is complete; TL adjudicates as a non-coder. Coding is split
(codebook §9): the three principal frameworks and a fixed random 30 % of the
study cells are coded by both; the remaining study cells are divided evenly
and coded by one coder each. Every resolution is logged
in `v2/coding/adjudication_log.csv`
(`cell_id, C1, C2, C3, final, rule_applied, resolved_by, note`).

**SS's v1 exposure.** SS produced the v1 coding. This does not inflate
agreement (α is computed against C3, who has not seen v1), but it could carry
v1 judgements into v2. Safeguards:
1. SS codes from the frozen codebook and the PDFs only, without opening the v1
   workbook, `03_coding/`, `05_synthesis/`, `docs/known_issues.md` or the
   ETECOM tables (ground rule 4).
2. Every rating needs a quote with PDF page or a logged term search (codebook §6),
   so carried-over judgements are auditable.
3. Pre-specified anchoring check: TL tabulates SS's v2 ratings against the v1
   ratings for the same cells and compares this with SHK-A's ratings. A
   markedly closer fit for SS than for SHK-A is reported as possible
   anchoring.
4. The paper states SS's v1 exposure as a limitation.

**LLM robustness pass (Task L).** An LLM codes all cells once, as a
sensitivity check. It does not count as a coder, does not enter α, and does not
influence adjudication. Nobody looks at its output before both human forms are
with TL.

**Library access:** SS and SHK-A both have EBSCO access (Tasks S and P).
Tasks F and C need the licensed full-text PDFs (ground rule 6).

Hours and target dates: see the plan and timetable in section 0.


## 2. Ground rules (apply to everyone)

1. **Follow the protocol documents exactly.**
   - Search: `v2/protocol/search_protocol_v2.md`
   - Coding: `v2/protocol/codebook_v2.md`

   If a rule does not fit a case, record the case in the notes column and ask TL.
2. **Never edit or delete** anything outside `v2/`. Within `v2/`, never edit:
   - `protocol/` (owned by TL);
   - existing files in `runs/` (each run is an evidence record).
3. **Work independently where told to.** Screeners and coders do not discuss
   individual decisions with each other until TL has collected both results.
4. **Coders work blind.** During coding, do not open any of these:
   - the top-level folders `03_coding/`, `05_synthesis/`, `docs/known_issues.md`;
   - the ETECOM paper's tables;
   - the other coder's form.

   This applies to SS as well, although she produced the v1 coding (see the
   safeguards in section 1). Nobody opens any LLM output (Task L) before both
   coding forms are with TL.
5. **Log everything.** The pipeline logs automatically. Manual steps are logged
   in the files named in each task.
6. **Do not share full-text PDFs** outside the project. Many are licensed to
   IU only.

## 3. Setup (once)

You need Python 3.10 or newer, Git, a Rayyan account (free) for screening, and a GitHub account. Send your GitHub user
name to TL to get access to the repository `Prof-it/slr-cloud`. Coders who
only do Task C do not need the repository (see Task C).

```bash
git clone https://github.com/Prof-it/slr-cloud.git
cd slr-cloud
python3 -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r 08_analysis/requirements.txt
python v2/pipeline/slr_pipeline.py -h   # should list ingest, dedup, filter, ...
```

Work on your own branch and never on `main`:

```bash
git checkout -b shk-<your initials>      # e.g. shk-mk
```

Every time you start working, run `source .venv/bin/activate` again in the
repository folder.

**Naming rules used throughout:**
- **Run ID:** `<date>_EBSCO_<variant>`, with the date as YYYY-MM-DD and the variant from protocol §3 (`V1`, `V1b`, `V2`, `V3`). Example: `2026-11-16_EBSCO_V2`.
- **Screener and coder IDs:** `S1` (SHK-A), `S2a` (TL), `S2b` (SS), `R1`/`R2` (SHK-A/SS), `C1` (SHK-A), `C2` (SS), `C3` (WA).

---

## Task G — Build the gold set (SS)

**Read first:** the eligibility criteria in Task T1, step 3, and
`v2/protocol/search_protocol_v2.md` §4 (recall validation) only. Do this
**before** any search variant is run. Do not read protocol §§2–3, which contain
the search strings: the gold set must be independent of them.

The scope covers two streams (protocol §2a, Option 2, agreed): **Stream 1**,
multi-cloud governance studies, and **Stream 2**, comparisons of cloud security
or governance frameworks (e.g. ISO/IEC 27001, NIST CSF, CSA CCM) even without a
multi-cloud focus. The gold set needs papers from both, because recall is
reported per stream.

1. From the reference lists of Diningrat et al. 2025, Ali et al. 2025 and
   Alouffi et al. 2021, collect primary studies published from 2020 onwards
   that meet the Task T1 inclusion criteria.
2. Scan the 2020–2026 issues and proceedings of Journal of Cloud Computing,
   IEEE CLOUD and Computers & Security for papers of either stream that
   meet the same criteria.
3. Add each paper as a row in `v2/search/gold_candidates.csv` with the columns
   of `protocol/gold_set.csv`: `doi`, `title`, `year`, `gold_source` (for
   example "cited in Ali 2025" or "JCC scan"), and in `notes` the stream:
   `ST1` (multi-cloud) or `ST2` (framework comparison).
4. Target: 15–25 papers in total, including the existing 10, with at least
   5 per stream (the existing 10 contain about 6 for Stream 1 and 3–4 for
   Stream 2). Commit and open a
   pull request "Gold set candidates". TL reviews the list and copies the
   accepted rows into `protocol/gold_set.csv`.

## Task S — Run a search variant (TL; written so it can be delegated)

**Read first:** `v2/protocol/search_protocol_v2.md`, §§1–3.

1. Log in to EBSCO through the IU library portal.
2. Open the advanced search and enter the string of the variant TL assigned,
   **exactly** as written in protocol §3.
   - If the interface rejects the syntax (for example the proximity operator
     `N10`), do not rewrite the string yourself. Send TL a screenshot of the
     error message.
3. Set **only** the publication-date filter (2020-01-01 to today). Do **not**
   set the peer-reviewed, language or source-type limiters: they remove
   conference papers without trace (protocol §1). The pipeline applies the
   language and document-type rules after export.
4. Note **two** numbers: the total at the top of the result list, and the
   unique count shown at the very end ("End of results: N unique records
   found"; scroll to the end to see it).
5. Export **all** results as **CSV**. If EBSCO limits the export size, export
   in consecutive batches until all results are exported, and keep every file.
6. Save the export(s) as `v2/search/exports/<run ID>.csv`. For batches, name
   them `<run ID>_part1.csv`, `<run ID>_part2.csv`, …
7. Add one row to `v2/protocol/search_iterations.csv`. This is the only file in
   `protocol/` you may edit. Fill in:
   - `run_id`, `date`, and `interface` (EBSCO Research);
   - `variant`;
   - `exact_string`: copy it from the search history in EBSCO, not from this README;
   - `filters`;
   - `hits_total` and `hits_unique`: the two numbers from step 4;
   - `exported`: the number of records in your export file(s) (should equal `hits_unique`).

   Leave the other columns empty; they are filled in by Task P.

## Task P — Process a run with the pipeline (TL; written so it can be delegated)

From the repository folder, with `.venv` active. Replace `<run ID>` with your
run ID throughout:

```bash
P=v2/pipeline/slr_pipeline.py
RUN=v2/runs/<run ID>
python $P ingest --run $RUN --db EBSCO v2/search/exports/<run ID>*.csv
python $P dedup  --run $RUN
python $P filter --run $RUN --config v2/pipeline/filter_rules.json
python $P recall --run $RUN --gold v2/protocol/gold_set.csv
python $P export --run $RUN
python $P prisma --run $RUN
```

Then:

1. Complete the row in `search_iterations.csv` from the `prisma` output.
   - `after_dedup` is records out of `dedup`.
   - `after_rules` is "Records to screen".
   - `gold_found`, `gold_total` and `recall` come from the gold-set recall line.
2. Open `$RUN/04_recall_report.csv`. For every gold paper marked `N`, search
   its title in EBSCO and note in the `notes` column why it was missed. Typical
   reasons:
   - not indexed;
   - indexed, but the title/abstract lacks a facet term (name the term);
   - removed by a filter.
3. Commit and push. Then open a pull request titled "Search run <run ID>" and
   assign TL:

   ```bash
   git add v2/search/exports v2/runs/<run ID> v2/protocol/search_iterations.csv
   git commit -m "Search run <run ID>"
   git push -u origin shk-<your initials>
   ```

TL decides which variant becomes the final search (protocol §4). **Do not
start Task T1 before TL has confirmed the final run in writing.**

## Task T1 — Title/abstract screening (S1 = SHK-A on all records; S2 = TL and SS on random halves)

**Design (TL, 2026-11-30).** Every record gets at least two independent, blind
decisions. S1 screens all records. The second decision is split between
**S2a (TL)** and **S2b (SS)** on two random halves of the records. Whoever
finishes their half continues with the other half; if time runs out, the
original halves are the commitment. A record that
**any** screener includes goes to full text (Task F); title/abstract
disagreements need no adjudication.

**Revision (TL, 2026-12-15).** SS screened all records (both halves). SHK's
screening ends on 15 Dec 2026 for capacity reasons; her decisions so far
count, and TL screens every record she left (filter: *at most 1 decision*),
so every record still receives at least two independent decisions. Because
SS included 41 % of all records (688 of 1693 incl. *maybe*), the any-include
rule would send about 700 records to full text. Title/abstract
disagreements are therefore **adjudicated by TL** after unblinding, instead
of going to full text automatically. TL also checks a random sample of 40
SS inclusions against the criteria. The rule was changed because of the
volume, before any pairwise agreement was looked at.

**Maybe decisions (SS, 2026-12-16).** Before unblinding, SS resolved all 26 of
her *maybe* decisions as include (8) or exclude (18), with blind mode on and
unchanged criteria. Her include and exclude decisions were not revisited.
Because Rayyan's *at most 1 decision* filter does not count *maybe*, three
records exported to part B (700 records, 15 Dec) now have two decisions in the
main review (filter count 697 on 17 Dec): `EBSCO:edsair.doi...........1a24252e987ec598d83da92c8bbc1e73`
(sub-b), `EBSCO:edseee.11158524` (sub-c), `EBSCO:edssjb.978.3.032.31130.6.19`
(sub-a). **Rule, fixed before any part B result was seen:** for these three, the
two main-review decisions count; the part B decision is recorded but not used.

**Consolidation rules (TL, 2026-12-17), fixed before unblinding:**
1. **Decisions:** *maybe* counts as include for every screener. Both include →
   full text; both exclude → excluded; include vs exclude → conflict. SS's
   resolved *maybe* decisions stand as recorded above; no other screener's
   *maybe* decisions are revisited.
2. **Conflicts:** SS vs TL conflicts are resolved by **consensus** of SS and TL
   (reason logged), so that TL does not adjudicate his own decisions. SS vs SHK
   and part B conflicts are **adjudicated by TL** as third reviewer. If SS and
   TL cannot agree, the record goes to full text. Every resolution is logged
   in `v2/screening/ta_conflicts_log.csv`
   (`record_id, decision_1, decision_2, resolution, resolved_by, reason`).
3. **Agreement:** Cohen's κ and percentage agreement per screener pair
   (SS–TL, SS–SHK, SS–part B screeners), on records both decided, before any
   conflict is resolved.
4. **Sample check:** 40 SS inclusions drawn at random (seed recorded) are
   checked by TL against the criteria.
5. **Labels:** exclusion reasons at title/abstract are kept where given but not
   required (PRISMA 2020 reports only counts at this stage). Stream labels
   `ST1`/`ST2` are assigned at full text by R1/R2, not added retrospectively.
6. **Frozen state:** SHK is set to viewer before unblinding; the export taken
   right after unblinding is the frozen screening state (main review:
   `2026-12-17_22-09-36` export, 1693 records); later changes in Rayyan do not
   count.
7. **Records sent to part B (A2, fixed before outcomes were computed):** for
   every record exported to part B because it lacked a definitive second
   decision (643 with SS only, 54 with SS plus an SHK *maybe*), the part B
   decision is the second decision; SHK's *maybe* on those 54 is recorded but
   not used. The three part B records with a definitive SHK decision follow
   the rule above (main review counts).
8. **Three decisions (52 records: SS, SHK, TL):** majority of three, *maybe*
   counting as include. All pairs enter the agreement statistics.

**Outcome and analysis (TL, 2026-12-26).** TL adjudicated 307 conflicts
(207 part B, 28 SS–SHK, 72 open SS–TL; export `2026-12-26_01-14-19`). For the
72 open SS–TL records TL's decision counts as his vote, not as an
adjudication (rule 2): 41 agreed exclusions, 25 agreed inclusions, 6 still in
disagreement and therefore full text. In total 113 records go to full text
(`ft-batch-3`, keyword `ta-adjudicated`); the resolution of every record is in
`ta_adjudication_TL_resolution.csv` (local). The analysis of the conflicts
showed screener patterns and gaps in the written guidance (known issues
#22–#34). **The title/abstract rules above stay as they were**; the
consequences apply from full text on (protocol amendment A1, §9).

**Input:** `v2/runs/2026-11-30_EBSCO_FINAL/05_screening.ris` (1705 records,
search date 30 Nov 2026). Each record carries the keyword `split-1` (853
records) or `split-2` (852 records), assigned at random
(`slr_pipeline.py export --split-seed 20261130`). After the Rayyan duplicate
check on 1 Dec 2026 (17 pairs: 12 deleted, 5 not duplicate; see
`v2/screening/rayyan_duplicate_log.csv`), **1693 records** are screened:
848 in `split-1`, 845 in `split-2`.

**Pace.** At most about **2 hours per day**. Do not rush: accuracy matters more
than speed. At 20–30 s per record, S1 needs about 12 h (6 working days),
S2a and S2b about 6 h each for their half.

### Setup (TL, once)
1. Create the Rayyan review "slr-cloud v2 screening", upload `05_screening.ris`,
   and invite SHK-A and SS as collaborators.
2. Turn **blind mode on**. It stays on until all three have finished.
3. Add the exclusion reasons `not-multicloud`, `no-governance`,
   `technical-only`, `not-research`, `not-peer-reviewed`, `other`, and the
   labels `ST1` and `ST2`.
4. Run Rayyan's duplicate detection once, before inviting anyone, and resolve
   each pair **by hand** (never the auto-resolver): the same paper in two
   copies (one without DOI or with broken characters) → *Delete* the worse
   copy; two versions of the same deposit (e.g. Zenodo) → keep the **latest**
   version; a preprint or repository copy of a published article → keep the
   publisher version; conference and journal version, or the same title in different
   years or venues → *Not duplicate* (separate reports, linked at full text);
   different papers with similar titles → *Not duplicate*. Note the number
   deleted: it goes into PRISMA as "duplicates removed in Rayyan". Log every
   deletion, and every pair kept with a notable reason (e.g. an integrity
   concern), in `v2/screening/rayyan_duplicate_log.csv`.

### Calibration (kick-off meeting, about 30 min)
All three screen the same 15–20 records from `v2/screening/trial/trial_40.ris`
(v1 records, not part of the main set) and discuss every disagreement against
the criteria below. No separate trial review.

### Screening (each screener)
1. **Which records.** Keep Rayyan's default view (*Undecided*, your own
   undecided records) and no sort.
   - S1 (SHK-A): all records.
   - S2a (TL): filter by keyword `split-1`. When none are left, switch to `split-2`.
   - S2b (SS): filter by keyword `split-2`. When none are left, switch to `split-1`.
   - If time runs out, stop once your own half is complete.
2. Decide on title and abstract only, with the criteria below.
   - **Include** if *all* hold:
     - peer-reviewed research (journal article or conference paper);
     - it concerns the security **governance** of cloud environments, that is,
       at least one of: governance structure, policy definition/enforcement,
       shared responsibility, risk posture/security monitoring, identity
       federation (codebook §3);
     - it addresses **two or more cloud providers** (multi-cloud, cross-cloud,
       cloud federation) **or** it compares cloud security frameworks or
       standards (e.g. ISO/IEC 27001, NIST CSF, CSA CCM), even without a
       multi-cloud focus (protocol §2a, Option 2).
     For an inclusion, add the label `ST1` (multi-cloud) or `ST2` (framework
     comparison), or both.
   - **Exclude** if any applies, and pick the reason: purely technical
     contribution without a governance element (`technical-only`); single
     cloud only (`not-multicloud`); no governance aspect (`no-governance`);
     editorial, tutorial, product description, news (`not-research`);
     preprint or no peer review (`not-peer-reviewed`); else `other` with a
     short note.
   - **If in doubt, include** ("maybe" counts as include). Unclear cases are
     resolved at full text.
3. **Progress, not decisions.** Report only how many records of your half
   are left, and when you have finished your half and moved to the other one.
   Nobody reports or discusses decisions before all three have finished.
4. Keep a short note `v2/screening/2026-11-30_EBSCO_FINAL_<ID>_notes.md`
   (ID = S1, S2a or S2b): start and end date, which halves you completed,
   records you were unsure about (record_id + one sentence).

### After screening (TL)
1. When all three have finished, turn blind mode off and export all records
   with every reviewer's decision, reason and labels as CSV to
   `v2/screening/2026-11-30_EBSCO_FINAL_rayyan.csv`.
2. Report agreement per pair (S1–S2a, S1–S2b; Cohen's κ and percent
   agreement) on the records both screened, and how many records were
   screened by three people.
3. Records included by both screeners go to Task F. TL adjudicates every
   disagreement (revision 2026-12-15) and logs it in
   `v2/screening/2026-11-30_EBSCO_FINAL_adjudication.csv`.

---

## Task C — Coding of the included studies (coders C1 and C2)

**Read first, completely:** `v2/protocol/codebook_v2.md`. TL tells you which
version is frozen; code only with that version.

**You receive from TL**, in the IU OneDrive folder TL shares with you:
- the frozen `codebook_v2.md`;
- the full-text PDFs of the included studies;
- your personal coding form `form_<your coder ID>.xlsx`.

You do **not** need the repository for this task.

**Your cells.** Your form contains only the cells assigned to you: all cells
of the three principal frameworks, the double-coded random 30 % of the study
cells, and your half of the remaining study cells (codebook §9). You are not
told which cells the other coder also codes.

**Calibration (about 2 h, together with TL and the other coder).** Two
sources are coded jointly to align your understanding of the rules. These
cells do not count towards agreement. After calibration you code alone.

**Independent coding.** In your form:

1. **Sheet `Sources`:** for each study, choose `S_scope`, `T_type`,
   `N_normativity` and `E_evidence_basis` from the dropdowns (codebook §7).
2. **Sheet `Cells`:** one row per study × dimension (D2–D6). For each row:
   - **`G` and `M`:** choose from the dropdowns. Rate them independently
     (codebook §4); apply the decision rules in §4.3.
   - **`aspects`:** enter the codes that apply, comma-separated, chosen only
     from `allowed_aspects` in the same row (codebook §5). For `*-other`, add
     a short label, e.g. `D5-other: incident response`.
   - **`quote`, `pdf_page`, `section`:** required for G2/G3 and M2/M3. Use a
     verbatim quote of at most 50 words. The page is the **PDF page number**
     shown by your PDF viewer, not the page number printed on the paper.
   - **`term_search_terms`, `term_search_hits`:** required for G1 and M1
     (codebook §6). TL gives both coders `term_counts_by_cell.csv`, which
     lists the hits and PDF pages for every term. Open the listed pages,
     check the hits, and copy the terms and the number of hits you checked
     into the two columns. The counts tell you where to look; the rating is
     still your judgement.
   - **`rule_applied`:** the rule ID(s) you relied on, e.g. `R-M2a`.
   - **`rationale`:** one or two sentences.
   - **`status`:** `final`, or `unresolved` if you cannot decide. Explain
     why in the rationale; do not guess.
3. Do not change the sheet structure, column order, cell IDs or dropdown values.
4. Save regularly. When finished, upload the form to the same OneDrive folder
   as `form_<your coder ID>_done.xlsx` and email TL.

**Blindness:** do not discuss individual ratings with the other coder before
TL confirms receipt of both forms. Do not look at the earlier (v1) coding
(ground rule 4).

---

## Task F — Full-text eligibility and quality scores (R1 = SS, R2 = TL)

R1 and R2 decide every full text independently, including the v1 studies;
disagreements are resolved by consensus between R1 and R2 (revision
2026-12-15: SHK no longer reviews full texts). SS judges the v1 studies from the full text and the criteria,
not from her v1 decisions.

For each record, enter in `v2/screening/<final run ID>_FT_<your ID>.csv`:
`record_id`, `decision` (include / exclude), `reason` (codes as in Task T1),
and the five quality scores Q1–Q5 (0–2 each, rubric in the paper's Table 4,
threshold 6/10). Decide on the full text; do not discuss with the other
reviewer until TL has both files. TL logs every disagreement and its
resolution.

**Revision (TL, 2026-12-17): full-text screening in Rayyan.** Step-by-step guide with an annotated screenshot: `v2/screening/FULLTEXT_SCREENING.md`. Full texts are
screened in a separate Rayyan review ("Multi-cloud SLR – full text", blind
mode on), imported in batches (`ft-batch-1`: the 184 records decided at
title/abstract on 17 Dec; later batches from resolved conflicts and part B).
R1 retrieves each full text (IU library access or open access only) and
saves a clean, unannotated copy as `<Rayyan ID of the full-text review>.pdf`
in a OneDrive folder shared with TL only (Rayyan uploads need a paid plan for
non-owners). Decisions are made in the Screening tab of this separate review;
the export maps each Rayyan ID to its `record_id`. Only IU members screen in
this review.

**R2 split (TL, 2026-12-21).** To free TL's capacity, R2 for `ft-batch-1` is
taken over by two volunteers (IU members): the 180 records with a correct PDF
are split at random (seed 20261221) into 90 for DN and 90 for LG, in portions of 20 (`portion-1` … `portion-5`; assignment in
`ft_R2_split_2026-12-21.csv`, local). Each screens alone in their own Rayyan
review, imported without any earlier decision, with the PDFs named by the
Rayyan ID of the main full-text review. After `portion-1`, TL compares their
decisions with R1 before they continue. TL remains R2 for the other four
records: three not retrieved by R1 (`edsbas.4B1FB5F6`, `edsoai.on1526498651`,
`edsoai.on1610818358`) and one with a wrong PDF (`edsbas.18431EC4`, file
`824433340.pdf` is a different paper by the same author; R1 re-screens it once
the correct PDF is found). Eleven PDFs are whole proceedings volumes; the
chapter is located by its title. R1–R2 disagreements are resolved by consensus
of R1 and the respective R2, with TL deciding where they cannot agree.

- **Codes for every full-text decision from 2026-12-26 on (amendment A1):** self-explanatory
  reasons and dimension labels; the full list, the decision order, the 2×2
  test (security × governance) and the keyword flags are in
  `v2/screening/FULLTEXT_SCREENING.md`. Inclusion requires at least one label
  (`ST1-D2` … `ST1-D6`, `ST2 own framework comparison`, `REVIEW secondary
  study`); ST1 **or** ST2 suffices. Rayyan's default reasons are not used.
- **Decisions with the old codes** (batches 1–2: `not-multicloud`,
  `no-governance`, `technical-only`, `not-research`, `not-peer-reviewed`,
  `not-retrieved`, `duplicate-report`, `out-of-period`, `low-quality`, `other`;
  labels `ST1`/`ST2`) stay as they are and are mapped at consolidation (table in
  the guide). The old reasons are no longer used. Only records that R1 and R2 both
  excluded with `not-multicloud`, `no-governance` or `technical-only` are
  re-checked against the new rules, by TL as adjudicator during consolidation
  (known issue #33); single exclusions surface as R1–R2 conflicts.
- **Rayyan reviews from 2026-12-26 (TL):** Rayyan cannot rename reasons, so
  each new round runs in a new review set up with the new codes only:
  batch 1 R2 continues in the existing reviews of DN and LG with the new
  codes added (their earlier decisions stay and are mapped). *Revision TL,
  2026-12-30:* R2 for `ft-batch-2` and `ft-batch-3` (353 records) is TL, in one
  R2 review of his own (filter by the batch keyword), imported without any R1
  decision.
- **R2 evidence aid (2026-12-30):** `v2/pipeline/ft_evidence.py` adds to each R2
  record an automated keyword summary (providers named, multi-cloud and hybrid
  terms, security governance terms per dimension, passages where both co-occur
  with PDF page, framework names, review and protection cues, source type,
  year) and neutral filter keywords (`ev-…`), and writes copies of the PDFs
  with colour highlights (yellow providers/multi-cloud, green governance,
  blue frameworks, orange protection cues). It makes no eligibility
  suggestion and uses no language model; the decision stays with the
  reviewer. Earlier screeners' T/A decisions are removed from the R2 import. For `ft-batch-1` the same aid was
  added on 2026-12-30 for DN and LG (`--split ft_R2_split_2026-12-21.csv`): one
  import per reviewer with `R2-<id>` and `portion-<n>` keywords, and
  highlighted copies in a `highlighted/` subfolder of their R2 folders. Their
  decisions already made stay in their existing reviews; the remaining portions
  can be screened in a new review from the evidence import. Both are merged by
  `record_id` at consolidation.
- **`ft-batch-3` (153 records, 2026-12-26):** 113 from the T/A adjudication;
  27 from the citation search in the reference lists of 55 in-scope reviews
  (`citation-search`, protocol §9.3); 13 agreed T/A exclusions with a
  source-type reason and a book, chapter or conference type (`audit-source-type`,
  protocol §9.4). Built by `v2/pipeline/build_ft_batch3.py` with the Crossref
  hints and the source-type flags in each record.
- **Citation-search set at title/abstract (62 records, SS and TL, blind):**
  reasons and labels as in the full-text guide, without the full-text-only
  codes; label `Need-full-text-to-judge` only together with *include*, when
  abstract and title do not settle the decision (protocol §9.3).
- **Whole proceedings volumes** (one record or PDF for a whole volume):
  `other-explain-in-note` ("whole volume, not a single study"); relevant single
  papers inside are found by snowballing. The eleven batch-1 PDFs of whole
  volumes were screened by locating the chapter; this is kept and reported.
- **Annotations:** R2 may highlight the passage an inclusion rests on in their
  own PDF copy; R1 does not annotate. R2 copies are built without annotations.
- **Quality (decided 2026-12-17):** eligibility is decided first. Only for a
  record that meets the eligibility criteria, the reviewer scores Q1–Q5 (0–2
  each, rubric in the paper's Table 4) as a Rayyan **note** in the fixed
  format `QS: Q1=a + Q2=b + Q3=c + Q4=d + Q5=e = total` (e.g. `QS: Q1=2 + Q2=1 + Q3=2 + Q4=1 + Q5=1 = 7`); notes are
  hidden in blind mode and are parsed and checked from the export. A total
  below 6/10 means exclusion with reason `low-quality`. The items are scored and
  summed as one instrument; no single item is an inclusion or exclusion
  criterion. Disagreements across the threshold are resolved by consensus of
  R1 and R2.
- **Title/abstract reasons outside the code list** are mapped when the
  exports are merged: `technical only` → `technical-only`; `Others` → `other`;
  `wrong study design` → checked per record and mapped to a protocol code
  (usually `not-research`). Reasons at title/abstract are reported for
  information only.

## Task W — Manuscript (TL drafts, SS reviews)

TL redrafts the manuscript from the v2 outputs, building on SS's earlier draft
(passages from the ETECOM 2026 paper are rewritten, because the IEEE text and
figures cannot appear verbatim in the open-access article). SS reviews the
full draft around 22–28 December and approves the final version.

## Task L — LLM robustness pass (TL)

Run only after the codebook is frozen and both human forms are with TL.

1. Script, prompt and model are fixed before the run: the frozen
   `codebook_v2.md` is the instruction, each full-text PDF is the input, and
   the output is one row per cell in the coding-form columns (G, M, aspects,
   quote, pdf_page, rule_applied, rationale). Temperature 0; record the exact
   model ID and the date.
2. Archive the prompt, the raw responses and the parsed table in
   `v2/coding/llm/` (PDFs stay out of git).
3. Compare the LLM table with the **adjudicated** human result: per-scale
   agreement (α, AC1) and a list of cells where they differ. TL checks a sample
   of LLM quotes against the PDFs and reports quote accuracy.
4. In the paper this is a sensitivity analysis only. No human rating is
   changed because of it. Disclose it in the AI-use statement.

## 4. Reference: what the pipeline does

| Command | Input | Output in the run folder | Purpose |
|---|---|---|---|
| `ingest` | EBSCO CSV, RIS or BibTeX exports | `01_records_ingested.csv` | One common record format |
| `dedup` | ingested records | `02_records_deduplicated.csv`, `02_duplicate_pairs.csv` | Merges records with the same DOI, the same title + year (±1), or near-identical titles (≥ 0.95 similarity). Same title with different DOIs is logged but not merged. |
| `filter` | deduplicated records + `filter_rules.json` | `03_records_eligible_for_screening.csv`, `03_excluded_by_rule.csv` | Excludes by year, document type, language, retraction, missing title; every exclusion is listed with its rule ID |
| `recall` | eligible records + `gold_set.csv` | `04_recall_report.csv` | Share of known relevant papers the search found |
| `export` | eligible records | `05_screening.csv`, `05_screening.ris` | Input for screening |
| `prisma` | `run_log.jsonl` | printed counts | Numbers for the PRISMA flow diagram |
| `sample` | screener-1 decisions | blind sample + separate answer key | Second screening (TL) |
| `snowball` | DOIs of included studies | `snowball_<direction>.csv` | Backward/forward citations via OpenAlex (TL) |
| `openalex-search` | query string | `openalex_search.csv` | Recall cross-check (TL) |
| `coding-form` | list of included studies | `form_<coder>.xlsx` | Blank coding form per coder (TL) |
| `build_ft_batch3.py` (separate script) | adjudication export, consolidation files, snowball output | `ft_batch3_rayyan.ris`, `ta_adjudication_TL_resolution.csv` | Full-text batch 3 with hints and source-type flags (TL) |
| `ft_evidence.py` (separate script) | R1 review exports, full-text PDFs, metadata checks | `r2_evidence.csv`, `r2_import_rayyan.ris`, `pdf/` (highlighted copies) | R2 evidence aid: keyword evidence and highlights, no eligibility suggestion (TL) |
| `snowball_reviews.py` (separate script) | in-scope reviews, `01_records_ingested.csv` | `snowball/` (candidates, reference log, sample of 50, summary) | Completeness check and citation search via review reference lists, OpenAlex (TL, on his machine) |
| `term_counts.py` (separate script) | folder of included full-text PDFs | `term_counts.csv`, `term_counts_by_cell.csv` | Hits and PDF pages for the codebook §6 term lists, per study and dimension; given to both coders for G1/M1 (TL) |

Every command appends one line to `run_log.jsonl` in the run folder. Do not
edit or delete this file.

## 5. Troubleshooting

| Problem | Fix |
|---|---|
| `ModuleNotFoundError: No module named 'openpyxl'` | The virtual environment is not active. Run `source .venv/bin/activate` in the repository folder. |
| `command not found: python` | Use `python3` instead of `python`. |
| `ingest` reports `missing_title` > 0 | The export file is incomplete or in another format. Re-export as CSV and tell TL which export option you used. |
| `dedup` or `filter` says a file is missing | Run the commands in the order of Task P, with the same `--run` folder. |
| You ran a command with a wrong option | Do not delete or edit files. Tell TL which command you ran; TL decides whether to start a new run folder. |
| OpenAlex commands fail with a network error | Set your e-mail for OpenAlex (`export OPENALEX_MAILTO=<your IU e-mail>`) and retry. If it still fails, report it; only TL runs these commands. |
| Excel changes the CSV (dates, special characters) | Save with "CSV UTF-8". Do not open and re-save pipeline output files; only the screening and coding files are edited by hand. |
