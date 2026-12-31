# Full-text screening in Rayyan (R1 = SS, R2 = second reviewer)

Rules: `v2/README.md`, Task F, and protocol amendment A1
(`v2/protocol/search_protocol_v2.md` §9). This page shows how to apply them in
the full-text reviews in Rayyan: **"Multi-cloud SLR – full text"** (batches 1
and 2, R1), the R2 reviews of each second reviewer, and the review for
`ft-batch-3` (from 2026-12-26 each new round has its own review with the new
codes only). **From 26 December 2026 on, for every remaining
and new decision, only the codes and labels below are used.** Decisions
already made with the old codes stay as they are and are mapped automatically.

![Rayyan full-text review, annotated](img/rayyan_fulltext_annotated.png)

*Screenshot from 17 Dec 2026; abstract blurred. The label and reason names in
the screenshot are the old ones.*

| # | Where | What to do |
|---|---|---|
| 1 | **Screening** tab | Screen here. This review contains only full-text records, so its Screening tab *is* the full-text stage. Do not use the "Full text screening" tab. |
| 2 | **Blind Mode** | Must be **on** until R1 and R2 have both finished. Only the owner (TL) can switch it. |
| 3 | **Rayyan ID** | File name of the PDF: `<Rayyan ID>.pdf` (e.g. `824433319.pdf`), saved in R1's OneDrive folder, shared with TL only. |
| 4 | **Screening criteria** (side bar) | All criteria, the quality rubric (Q1–Q5) and the note format. Rayyan numbers the items itself (I1, I2, …). **Copy** copies the whole item; never paste the full item text as a label or reason. |
| 5 | **Include / Maybe / Exclude** | Final decision is include or exclude. *Maybe* is only a temporary marker. |
| 6 | **Reason / Label** | Exclusion: exactly one reason (table below). Inclusion: **at least one label**, more if they apply. If blind mode hides the prepared reasons or labels, create them yourself with exactly the same spelling. |
| 7 | **Add note** | Inclusion: the quality score (format below). Exclusion: a short note where the reason asks for it. |
| 8 | **Keywords and abstract header** | Each record carries hints: `flag-…` keywords and a header in square brackets before the abstract (T/A history, metadata check, source type). Read them first; they say what to check, not what to decide. |
| 9 | **Analyze**, **Ratings**, **Use with AI tools** | Do not use. AI-assisted screening is not part of the protocol. |

## What you decide

A paper is included if **ST1 or ST2** applies (one is enough) and it passes
the source and quality checks (the publication period is checked automatically). `REVIEW` replaces ST1/ST2 for papers
that review other papers.

- **ST1 – cross-provider security governance:** at least two independent
  cloud providers *in substance* (not only in the introduction or
  motivation), and at least one **security governance function** across them:
  deciding and overseeing (D2), defining or enforcing rules (D3), allocating
  responsibility between provider(s) and customer (D4), checking risk posture
  or security status (D5), establishing identity and trust (D6). Conceptual
  work and implementations count alike. Naming providers is not required:
  multi-cloud as the subject counts, conceptual work included. Hybrid is not multi-cloud: count independent cloud providers,
  not places. One public cloud plus on-premises, a provider's private plus
  public cloud, or several regions or accounts of one provider are not ST1;
  on-premises plus two or more providers (hybrid multi-cloud) counts. If the
  title says "hybrid" but the body governs across two providers, the content
  decides.
- **ST2 – framework comparison in a cloud context:** the paper itself
  compares two or more **security** governance frameworks or standards (e.g.
  ISO/IEC 27001, NIST CSF, CSA CCM, BSI C5) in a cloud context, with a named
  criterion and a result per framework. Multi-cloud is **not** required.
- **REVIEW – secondary study:** a literature review, survey or mapping study
  whose topic falls under ST1 or ST2. If the paper compares *framework
  documents* itself, it is ST2; if it compares or summarises *other papers*, it
  is `REVIEW`.

**The 2×2 test for every topic.** Only one quadrant is in scope:

| | Governance function (decide, assign, enforce, check, identify) | No governance function |
|---|---|---|
| **Security** | in scope | `security-protection-mechanism-only` |
| **No security** | `governance-but-not-security` | `neither-security-nor-governance` |

A protection mechanism (an encryption scheme, an intrusion detector, an
access-control algorithm) judged on performance figures is not a governance
function, even across several clouds. AI or ML in the title changes nothing in
this test.

**One passage is enough to include; the coder later codes all of them.** For
ST1 you need at least one passage that states a cross-provider security
governance *problem*, *requirement* or *implementation*, belongs to one of the
five topics, and is specific enough to quote with a page number. Motivation
sentences ("multi-cloud is complex"), generic claims and performance figures
alone are not such a passage. If you find none, exclude with
`no-codable-evidence`, after a quick search of the PDF for: multi-cloud,
multicloud, cross-cloud, inter-cloud, federat, CSPs (write the hit count in the
note, e.g. `term search: 3 hits, none codable`).

## Steps per record

1. **Get the full text** (IU library access or open access only) and save a
   clean copy as `<Rayyan ID>.pdf` (3) in your OneDrive folder shared with TL
   only. Before `full-text-not-obtainable`, try in this order: the DOI link,
   the publisher's page (many articles are open access), the IU library, and
   Google Scholar; note what you tried. TL then tries interlibrary loan
   before the decision is final. A Zenodo-only or preprint copy is not
   "not obtainable" but `preprint-no-peer-reviewed-version-found` (step 2).
2. **Check the source.**
   - Repository copy only (Zenodo, SSRN, arXiv, ResearchGate, a university
     repository): look for a peer-reviewed journal or conference version and
     screen that one. None: `preprint-no-peer-reviewed-version-found`.
   - Conference paper in a book series (Lecture Notes …, CCIS, AISC, LNNS,
     IFIP, Springer Proceedings): a conference paper, eligible.
   - Book or chapter outside such a series: eligible only if the publisher or
     the volume documents peer review; otherwise
     `book-or-chapter-without-peer-review`. Practitioner books (Packt, Apress,
     O'Reilly, "[electronic resource]") are excluded this way.
   - Thesis: `thesis-not-peer-reviewed`; mention a published paper from it in
     the note if you find one.
   - News, tutorial, product text, white paper: `news-tutorial-or-product-text`.
   - Whole proceedings volume instead of one paper:
     `other-explain-in-note` with the note "whole volume, not a single study".
3. **Publication year: nothing to do.** The period (1 Jan 2020 – 30 Nov
   2026) is checked automatically against the Crossref metadata at
   consolidation, because many PDFs show no publication year; TL sets
   `published-outside-2020-to-cutoff` where needed. Screen the record on its
   content as usual.
4. **ST1, ST2 or REVIEW?** Neither ST1 nor ST2 applies:
   `not-about-cloud` (no cloud context at all), or
   `not-multicloud-and-no-framework-comparison` (one provider, or cloud in
   general without multi-cloud), or the matching 2×2 code (if the topic is
   not security governance). Same study as another record: `same-study-as-another-record`,
   naming the other record in the note.
5. **Codable passage** (ST1) or comparison result (ST2) found? If not:
   `no-codable-evidence`, with the term-search note.
6. **Only if you would include:** score Q1–Q5 (0–2 each) with the rubric in
   the side bar and add a note in exactly this format:

   ```
   QS: Q1=2 + Q2=1 + Q3=2 + Q4=1 + Q5=1 = 7
   ```

7. Total **≥ 6**: include, with every label that applies. Total **< 6**:
   `quality-score-below-6`.

**Evidence aid for R2 (from 2026-12-30):** R2 records can carry an automated
keyword summary above the abstract (`[R2 EVIDENCE: …]`: providers named,
multi-cloud terms, governance terms per dimension, passages where both occur
together with the PDF page, framework names, protection and review cues) and
`ev-…` keywords to filter similar records; highlighted PDF copies show the same
terms in colour. These are search aids, not suggestions: a hit is not evidence
of eligibility, and a missing hit is not evidence against it. Read the passage
and decide.

**R2 only, optional:** you are encouraged to highlight or annotate the
passage you based an inclusion on in your copy of the PDF, so the coders find
it quickly. R1 does not annotate: R2 must see a clean copy.

## Codes

**Labels (inclusion; at least one, several allowed):**

| Label | Use when the paper … |
|---|---|
| `ST1-D2 security governance structure` | addresses decision rights, oversight or risk strategy across providers |
| `ST1-D3 security policy and enforcement` | defines or enforces one security policy across providers (e.g. policy as code, guardrails) |
| `ST1-D4 shared responsibility` | allocates or reconciles security obligations between provider(s) and customer, incl. responsibility for keys |
| `ST1-D5 risk posture and monitoring` | assesses risk or monitors security status across providers (posture, aggregation, reporting) |
| `ST1-D6 identity and federation` | establishes identity, trust or lifecycle across providers |
| `ST2 own framework comparison` | compares security frameworks or standards itself, in a cloud context |
| `REVIEW secondary study` | reviews other papers on an ST1 or ST2 topic |

**Reasons (exclusion; exactly one), in the order of the steps:**

| Reason | Means |
|---|---|
| `full-text-not-obtainable` | no full text via IU library or open access |
| `preprint-no-peer-reviewed-version-found` | repository copy only, no peer-reviewed version |
| `book-or-chapter-without-peer-review` | book or chapter (not a conference series) without documented peer review |
| `thesis-not-peer-reviewed` | bachelor, master or doctoral thesis |
| `news-tutorial-or-product-text` | not research: news, tutorial, product or vendor text |
| `published-outside-2020-to-cutoff` | set by TL at consolidation (automatic year check), not by screeners |
| `not-about-cloud` | no cloud context at all, so neither ST1 nor ST2 |
| `not-multicloud-and-no-framework-comparison` | one provider, or cloud in general without multi-cloud, and no framework comparison |
| `security-protection-mechanism-only` | security, but only a protection mechanism, no governance function |
| `governance-but-not-security` | governance, but not security governance (cost, FinOps, generic IT governance) |
| `neither-security-nor-governance` | neither (e.g. scheduling, performance, migration) |
| `no-codable-evidence` | on topic, but no passage that can be coded (note the term search) |
| `same-study-as-another-record` | duplicate report; name the other record |
| `quality-score-below-6` | eligible, but QS total below 6 |
| `other-explain-in-note` | anything else, explained in the note |

Rayyan's default reasons are not used, and no other codes may be created.
The old reasons are no longer used; new rounds (batch 2 R2, batch 3) run in
new Rayyan reviews that contain only these codes. If a PDF's title does
not match the record, check the DOI on the publisher's page before deciding:
it can be the wrong file or a wrong title page. If the PDF is a whole volume
and the record a single paper, find the paper by its title and screen only
that.

**Mapping of the old codes** (automatic at consolidation): `not-retrieved` →
`full-text-not-obtainable`; `not-peer-reviewed` → the matching source-type
code; `not-research` → `news-tutorial-or-product-text`; `out-of-period` →
`published-outside-2020-to-cutoff`; `duplicate-report` →
`same-study-as-another-record`; `low-quality` → `quality-score-below-6`;
`other` → `other-explain-in-note`. `not-multicloud`, `technical-only` and
`no-governance` are not mapped one-to-one: where both reviewers excluded a
record with one of them, it is re-checked (known issue #33). Old labels `ST1`
and `ST2` count as ST1 and ST2 without a dimension.

## Keyword flags

| Flag | What to check |
|---|---|
| `flag-book-series-conference-paper-counts-as-peer-reviewed` | treat as a conference paper |
| `flag-book-or-chapter-eligible-only-if-peer-review-documented` | look for the publisher's or volume's peer-review statement |
| `flag-thesis-not-peer-reviewed-find-published-paper` | thesis; look for a published paper |
| `flag-news-or-trade-item-check-if-research` | probably not research |
| `flag-whole-proceedings-volume-exclude-with-note` | whole volume, not one paper |
| `flag-zenodo-copy-screen-journal-version-if-any` | Zenodo copy; find the journal version |
| `flag-no-doi-check-source-and-peer-review` | no DOI; check the source |
| `flag-preprint-find-peer-reviewed-version` | preprint; find the peer-reviewed version |
| `flag-year-differs-at-crossref-checked-by-tl` | year differs at Crossref; TL checks it, no action for you |
| `flag-…-differs-at-crossref-check-…` | title, author, venue, type or DOI differs at Crossref; check that the PDF is the right paper and its source type |
| `flag-doi-found-by-crossref-check-version` | the record had no DOI; Crossref found one: screen that version |
| `flag-not-found-at-crossref-check-source` | not found at Crossref; often a repository or trade item |
| `citation-search` | found in a review's reference list, not by the database search |
| `audit-source-type` | excluded at T/A for its source type; re-assessed under step 2 |

## After screening (TL)

TL exports the review after both reviewers have finished, switches blind mode
off, and merges the export with the title/abstract results by `record_id`
(stored in each record's notes). R1–R2 disagreements, open *maybe* decisions
and disagreements across the quality threshold are resolved by consensus.
R2's PDF copies are built without annotations.
