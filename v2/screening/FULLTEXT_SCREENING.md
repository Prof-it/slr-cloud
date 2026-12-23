# Full-text screening in Rayyan (R1 = SS, R2 = TL)

Rules: `v2/README.md`, Task F. This page shows how to apply them in the Rayyan
review **"Multi-cloud SLR – full text"**.

![Rayyan full-text review, annotated](img/rayyan_fulltext_annotated.png)

*Screenshot from 17 Dec 2026; abstract blurred.*

| # | Where | What to do |
|---|---|---|
| 1 | **Screening** tab | Screen here. This review contains only full-text records, so its Screening tab *is* the full-text stage. Do not use the "Full text screening" tab. |
| 2 | **Blind Mode** | Must be **on** until R1 and R2 have both finished. Only the owner (TL) can switch it. |
| 3 | **Rayyan ID** | File name of the PDF: `<Rayyan ID>.pdf` (e.g. `824433319.pdf`), saved in R1's OneDrive folder, shared with TL only. |
| 4 | **Screening criteria** (side bar) | All criteria, the quality rubric (Q1–Q5) and the note format. Rayyan numbers the items itself (I1, I2, …); each item starts with its code, e.g. `ST1 (multi-cloud)` or `Q1: …`. **Copy** copies the whole item; never paste the full item text as a label or reason. Labels: `ST1 (multi-cloud)` / `ST2 (framework comparison)` or just `ST1` / `ST2`; reasons: the code only (e.g. `not-multicloud`). |
| 5 | **Include / Maybe / Exclude** | Final decision is include or exclude. *Maybe* is only a temporary marker. |
| 6 | **Reason / Label** | Exclusion: one reason code. Inclusion: label `ST1` and/or `ST2`. If blind mode hides the prepared reasons or labels, create them yourself with exactly the same spelling. |
| 7 | **Add note** | Inclusion: the quality score (format below). Exclusion: copy the matching exclusion criterion from the side bar into the note; for `duplicate-report` and `other`, add a short explanation. |
| 8 | **Analyze** | Do not use. |
| 9 | **Ratings**, **Use with AI tools** | Do not use. The owner has switched *Use with AI tools* off for every criterion; AI-assisted screening is not part of the protocol. |

## Steps per record

1. Get the full text (IU library access or open access only) and save a clean,
   unannotated copy as `<Rayyan ID>.pdf` (3) in your OneDrive folder
   shared with TL only, the same folder as the framework files.
   No full text available: exclude with `not-retrieved`.
2. **Check where the full text comes from.** If you only find a repository
   copy (Zenodo, SSRN, arXiv, ResearchGate, a university repository), check
   whether the work was published in a peer-reviewed journal or conference.
   If not: `not-peer-reviewed`. If yes, screen the published version.
3. **Check the publication year on the PDF.** Repository metadata can show the
   harvest year instead (known issue #18). Published before 2020: exclude with
   `out-of-period` and note the year.
4. **Exclusion criteria.** If one clearly applies, exclude with that reason.
   Same study as another record: `duplicate-report`, and name the other
   record in a note. No quality scoring is needed for any exclusion.
5. **Only if you would include:** score Q1–Q5 (0–2 each) with the rubric in
   the side bar and add a note in exactly this format:

   ```
   QS: Q1=2 + Q2=1 + Q3=2 + Q4=1 + Q5=1 = 7
   ```

6. Total **≥ 6**: include, with label `ST1` and/or `ST2`.
   Total **< 6**: exclude with reason `low-quality`.

## Codes

| Inclusion (labels) | Exclusion (reasons) |
|---|---|
| `ST1 (multi-cloud)` or `ST1` | `not-multicloud`, `no-governance`, `technical-only`, `not-research`, `not-peer-reviewed` |
| `ST2 (framework comparison)` or `ST2` | `out-of-period`, `low-quality`, `not-retrieved`, `duplicate-report`, `other` (with note) |

Rayyan's default reasons are not used. Both label spellings are merged automatically by their code (`ST1`, `ST2`).

## After screening (TL)

TL exports the review after both reviewers have finished, switches blind mode
off, and merges the export with the title/abstract results by `record_id`
(stored in each record's notes). R1–R2 disagreements, open *maybe* decisions
and disagreements across the quality threshold are resolved by consensus.
