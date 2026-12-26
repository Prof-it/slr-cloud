# Codebook v2 — Generic Coverage (G) vs. Multi-Cloud Operationalisation (M)

**Status: v2.4 (TL, 2026-12-26; changes for academic studies only, see change log); FROZEN v2.3 (TL, 2026-12-17), for coding; v2.2 2026-12-16; v2.1 2026-12-16; v2.0 frozen 2026-12-15. SS's review comments are incorporated in
v2.1; any later change is versioned and logged in
the change log below, and cells already coded are re-checked against it.**

## 1. Purpose and what changes from v1

v1 rated each source × dimension cell on one Yes/Partial/No scale. That scale
mixed two questions: whether a governance capability is covered at all, and
whether it is operationalised across heterogeneous providers. It also
mixed two kinds of source: a framework *provides* a provision, whereas a paper
*reports on* a problem or mechanism (`03_coding/audit_v1_flags.csv`, A01–A17).

v2 separates these concerns:

| v1 | v2 |
|---|---|
| D1 "multi-cloud environment focus" as a dimension | Source-level attribute **S** (scope). D1 is no longer a coded dimension, because multi-cloud operationalisation is now measured *within* every dimension by M. |
| Yes / Partial / No per cell | Two independent ordinal ratings per cell: **G1–G3** and **M1–M3** |
| One scale for frameworks and papers | Same G/M levels, **source-type-specific anchors** (§4); papers additionally carry **E** (evidence basis) |
| Absence (No / n/a) supported by a scope sentence | Absence supported by a **logged term search** in the full text (§6) |
| Gap categories read off dimension codes | Gaps derived by an explicit **gap rule** over G/M ratings (§8) |

## 2. Unit of analysis

One **cell** = one source × one dimension (D2–D6). Each cell receives:
`G`, `M`, `aspects` (multi-select, §5), `evidence` (≥1 quote with PDF page
and section, or a term-search record for G1/M1), and `rationale` (one or two
sentences referencing the decision rule applied, e.g. "M2 per R-M2a").

Source-level attributes (once per source): `S` scope, `T` source type,
`N` normativity, and for academic studies `E` evidence basis, `A` AI context
and `X` aspect outside D2–D6 (§7).

**Which sources get cells (v2.4):** the principal and robustness frameworks,
and **primary academic studies** included as ST1 (full-text labels
`ST1-D2` … `ST1-D6`). Studies included as `ST2 own framework comparison` or
`REVIEW secondary study` get a mini record instead (§7b) and no G/M cells. The
full-text label names the dimension of the first qualifying passage only; the
coder codes all dimensions and all passages.

## 3. Dimensions

| ID | Dimension | Includes | Excludes (code elsewhere) |
|---|---|---|---|
| D2 | Governance structure | Decision rights, governance roles and oversight, risk-management strategy, governance of provider relationships (cf. NIST CSF GV.OC/RM/RR/OV/SC; ISO/IEC 27001 Cl. 4–6, 9) | Allocation of security *duties* between provider and customer → D4 |
| D3 | Policy definition and enforcement | Security policies and their technical or organisational enforcement: configuration baselines, policy-as-code, preventive guardrails, authorisation policy rules | Identity establishment, trust and lifecycle → D6; detective monitoring → D5 |
| D4 | Shared responsibility and accountability | Allocation of security obligations between provider(s) and customer, responsibility matrices (SSRM), accountability for keys and encryption, contractual or SLA allocation | Internal role assignment within the customer organisation → D2 |
| D5 | Risk posture and security monitoring | Risk identification and assessment, continuous monitoring, CSPM, logging/telemetry, aggregation and normalisation of posture data, reporting obligations | Incident response procedures (record as aspect D5-other) |
| D6 | Identity and federation | IdP–RP trust, federation protocols (SAML, OIDC, OAuth), identity lifecycle (provisioning, de-provisioning), token validation, cross-provider identity mapping | Generic authorisation policy rules → D3 |

**Protection mechanisms are not coded (v2.4, academic studies).** A segment
is coded only if its object is a security *governance function*. Content that
improves a protection mechanism and is judged on performance is not coded in
any dimension, also when the study is included for other passages:

| Dim. | Not coded (protection mechanism) | Still coded |
|---|---|---|
| D2 | — | — |
| D3 | design or tuning of individual firewall, IDS or access-control rules and algorithms | one security policy defined and enforced across providers |
| D4 | encryption algorithms and schemes | allocation of responsibility for keys and encryption (`D4-keys`) |
| D5 | detection or classification algorithms judged on detection rate or accuracy | posture visibility, aggregation, normalisation and reporting across providers |
| D6 | cryptography of authentication schemes | trust establishment, lifecycle, token interoperability, identity mapping |

For normative documents nothing changes: a numbered control that requires
processes or measures (e.g. for authentication or cryptography) is a
governance provision and is coded as before.

**Tie-breaker:** if a segment fits two dimensions, code it in the dimension
named by the segment's *governance object* (what is being governed). If it
fits both equally, code it in both and mark `dual=Y`. Dual-coded segments
are reported.

## 4. Rating scales

G and M are rated **independently**. Constraint check: `M3` with `G1` is
allowed but triggers adjudicator review.

### 4.1 G — generic coverage (is the capability addressed at all?)

| Level | Normative document (provides) | Academic study (contributes) |
|---|---|---|
| **G1** absent / mention | Term or topic appears at most in passing; no requirement, guidance or outcome statement | Topic mentioned in passing (e.g. in a list, introduction, future work) |
| **G2** general | A requirement, guidance or outcome is stated at objective level, without implementation specification | The capability is discussed substantively (analysed, compared, or problematised) without a specified mechanism |
| **G3** specified | Control-, subcategory- or clause-level requirement with implementation guidance or verifiable criteria | A concrete mechanism, model, or procedure for the capability is specified (architecture-agnostic or single-provider) |

### 4.2 M — multi-cloud operationalisation (is it specified across heterogeneous providers?)

| Level | Normative document | Academic study |
|---|---|---|
| **M1** none | No content on applying the capability across two or more independent providers | No cross-provider content for this dimension |
| **M2** acknowledged | Multi-cloud or cross-provider situation acknowledged, or advisory statement ("organisations should consider …"), without a mechanism | Cross-provider problem described, argued or evidenced for this dimension, without a proposed mechanism |
| **M3** mechanism | Explicit mechanism for applying, reconciling, enforcing, monitoring or auditing the capability across ≥2 independent providers (procedure, required artefact, requirement, or reference architecture) | A mechanism for cross-provider operation of the capability is proposed (record evaluation status in E) |

### 4.3 Decision rules

- **R-M3a (all three must hold):** the segment (i) explicitly refers to two or more independent providers or to "multiple CSPs/clouds"; (ii) specifies *what* is to be done or produced, not only that something is a challenge; (iii) is actionable without further design, i.e. it names a procedure, artefact, requirement or architecture.
- **R-M3b:** naming providers in an example, or listing cross-provider tools (e.g. Azure Arc, Anthos), is **not** a mechanism unless R-M3a(ii)–(iii) hold.
- **R-M2a:** a cross-provider *problem* statement for the dimension → M2, even if well evidenced empirically. Evidence strength goes into E, not M.
- **R-M2b:** advisory multi-cloud statements in normative documents ("should", "consider") without (ii)–(iii) → M2.
- **R-G3a:** for normative documents, G3 requires a numbered control, subcategory or clause *and* either implementation guidance or a verifiable criterion; a clause title alone → G2. Only the document listed in `frameworks.csv` is coded, not companion documents (e.g. ISO/IEC 27001 without ISO/IEC 27002). A numbered control statement that states a checkable requirement counts as a verifiable criterion (v2.1).
- **R-G2a:** for academic studies, discussion that only cites other work for the capability → G1 unless the study analyses it.
- **R-S:** S is coded from the source's stated scope (abstract, introduction, method), not from individual segments.
- **R-ABS:** G1 or M1 requires a completed term search (§6). Without it the cell is `unresolved` and cannot be finalised.
- **R-D4 (v2.1):** supplier or third-party controls are rated for D4 by whether they allocate obligations:
  - **G3:** a numbered control or clause requires an explicit allocation of security responsibilities between provider and customer, with guidance or a verifiable criterion (e.g. responsibility matrix, obligations to be defined in the agreement);
  - **G2:** security obligations must be agreed or assigned with suppliers or providers (contract, SLA) without specifying the split (e.g. generic supplier-agreement controls);
  - **G1:** only supplier risk assessment, selection or monitoring, without allocation of obligations.
  M is coded as usual (M1 unless cross-provider content). Record `R-D4` in `rule_applied`.
- **R-NORM:** normativity (binding / voluntary / advisory) is recorded in N and **never** changes G or M. The guidance–obligation distinction (v1 CRPNG-2) is analysed from N × M, not coded into M.

## 5. Aspects (multi-select per cell; feed gap instances)

| Dim. | Aspect codes |
|---|---|
| D2 | `D2-roles`, `D2-oversight`, `D2-risk-strategy`, `D2-provider-mgmt`, `D2-other` |
| D3 | `D3-sync` (one policy kept consistent across providers), `D3-translate` (mapping one policy to provider-native mechanisms, e.g. SCP / Azure Policy / GCP Org Policy), `D3-enforce` (enforcement or guardrail mechanism), `D3-other` |
| D4 | `D4-allocate` (allocation of duties), `D4-reconcile` (reconciling differing provider models), `D4-keys` (encryption and key-management boundaries), `D4-other` |
| D5 | `D5-assess` (risk identification/assessment), `D5-monitor` (continuous monitoring, CSPM), `D5-normalise` (aggregation and normalisation across providers), `D5-other` |
| D6 | `D6-trust` (IdP–RP trust establishment and audit), `D6-lifecycle` (provisioning, de-provisioning, synchronisation), `D6-token` (token validation, protocol interoperability), `D6-mapping` (cross-provider identity or role mapping), `D6-other` |

`*-other` requires a free-text label. Recurring `other` labels (≥2 sources)
are proposed as new aspects through the change log (abductive extension).

## 6. Evidence requirements

- **Positive ratings (G2/G3, M2/M3):** ≥1 verbatim quote of up to 50 words, with the **PDF page number** (not the journal page) and section heading.
- **PDF page (v2.1):** `pdf_page` is the page's position in the PDF file (page 1 = first page of the file), not the number printed on the page.
- **Non-PDF sources (v2.1):** for spreadsheets (e.g. CSA CCM) enter `tab / control ID / row` in `pdf_page` (e.g. `CCM / IAM-01 / 112`); for web pages, the URL with anchor and access date.
- **Source copy (v2.1):** for each normative document, record in the Sources sheet (`notes`) the exact edition and where the copy was obtained (e.g. IU library, publisher download). Use only official or licensed copies; never commit standard texts or coding forms to the public repository.
- **Absence (G1, M1):** record the term search performed in the full text. Use the dimension term list below plus the multi-cloud terms for M: `multi-cloud, multicloud, multiple cloud, cross-cloud, inter-cloud, federat*, heterogeneous provider*, CSPs`. Record the number of hits inspected.

| Dim. | Minimum search terms |
|---|---|
| D2 | governance, oversight, role*, responsibilit*, risk strategy |
| D3 | policy, polic*, enforce*, guardrail, configuration, baseline |
| D4 | shared responsibility, SSRM, responsibility model, accountab*, key management |
| D5 | monitor*, posture, CSPM, risk assess*, logging, telemetry |
| D6 | identity, federat*, IdP, SAML, OIDC, OAuth, provisioning, token |

## 7. Source-level attributes

| Attr. | Levels |
|---|---|
| **S** scope | S0 single-cloud or architecture-agnostic · S1 hybrid (cloud + on-premises) · S2 multi-cloud conceptual or review scope · S3 multi-cloud operational (≥2 concurrent public providers implemented, benchmarked or evaluated) |
| **T** type | normative standard · normative framework · normative guidance · empirical · design/artefact · review/SLR · survey · reference model |
| **N** normativity | binding (certifiable) · voluntary framework · advisory guidance · n/a (academic) |
| **E** evidence basis (academic, for M2/M3 cells) | E1 asserted or cited · E2 literature synthesis · E3 lab/simulation evaluation · E4 field or case evaluation |
| **A** AI context (academic, v2.4) | none · `AI-object` (governance *of* AI/ML workloads across providers) · `AI-tool` (AI/ML used *as an instrument* of governance) · both. AI in the broad sense, incl. classic ML. |
| **X** aspect outside D2–D6 (optional, v2.4) | free text: a security governance aspect the paper treats that fits none of D2–D6 (e.g. sovereignty or jurisdiction, exit and portability). Recurring entries (≥ 2 sources) are reported as a finding. |

### 7b. Mini records for ST2 and REVIEW (v2.4)

One row per study, no cells, no agreement statistics (single coder, checked by
the adjudicator):

| Field | ST2 own framework comparison | REVIEW secondary study |
|---|---|---|
| frameworks / scope | frameworks or standards compared | review type, period, number of studies |
| dimensions | D2–D6 addressed | D2–D6 addressed |
| result | coverage result per framework and dimension, with PDF page | gaps or findings reported, with PDF page |
| cross-provider | yes / no | yes / no |
| use | triangulation of the framework G ratings (FW-01–FW-03) | positioning in the discussion; recall check (cited primary studies vs. our corpus) |

## 8. Gap rule (replaces v1 derivation)

For dimension *d* and aspect *a*, a **coverage–operationalisation gap** is
recorded if all three hold:

1. **Frameworks cover it generically:** ≥2 of the principal frameworks have G ≥ G2 on *d* **and** M ≤ M2 on *d* with aspect *a* absent from any M3 cell.
2. **The literature reports it:** ≥2 independent **primary** academic studies have M ≥ M2 on *d* with aspect *a*. Reviews are not counted (v2.4), so that evidence is not counted twice.
3. **Unless resolved in the literature:** no academic study has M3 with aspect *a* and E ≥ E3. If one does, the gap is recorded as "*addressed in literature, not in frameworks*".

Every gap instance lists the cell IDs satisfying (1)–(3). Instances
supported only by (1), without literature evidence, are labelled
*inference* and reported separately.

**SRQ4 (v2.4):** for every gap, the M3 cells of primary studies with the same
dimension and aspect are listed with their evidence basis E; this list answers
SRQ4 without further extraction. ST2 mini records are compared with the
framework G ratings (agreement or disagreement per framework and dimension) and
reported as triangulation.

## 9. Coding procedure and reliability

1. **Calibration:** both coders and the adjudicator code 2 sources (1 framework, 1 study) jointly. These cells are excluded from agreement statistics. Rules are clarified and the codebook is frozen. *Revision 2026-12-15:* calibration is one joint session on 15 Dec 2026 on selected cells of a framework outside the three principal ones (BSI C5:2020, `v2/coding/calibration.csv`), so that all principal-framework cells stay in the agreement statistics. If C2 cannot attend, C2 codes the same cells alone, compares them with the session's consensus coding and resolves differences with the adjudicator in writing; this is logged. Calibration on a study follows once the included set is final.
2. **Independent coding (split design, fixed before coding):** all cells of the three principal frameworks are coded by both coders, because the gap rule (§8) depends on them. Of the remaining study cells (primary studies only), a random 30 % (seed recorded; 25 % if more than 25 sources are included) is coded by both; the rest is divided evenly and coded by one coder each. Coders work blind to each other and without consulting v1 ratings, using the coding form (`coding_form_v2.xlsx`). C2 (SS) produced the v1 coding; the safeguards and the pre-specified anchoring check are in `v2/README.md` §1 and are reported as a limitation.
3. **Agreement:** computed per scale on the double-coded cells only (frameworks and the random sample; reported separately and pooled). Report Krippendorff's α (ordinal) for G and M separately, percent agreement, and Gwet's AC1. Report κ only alongside AC1, given skewed categories. Aspects use per-code agreement (Jaccard).
4. **Threshold:** α ≥ 0.667 to proceed. Below that, revise rules once, re-code a fresh sample, and report both rounds.
5. **Adjudication:** the adjudicator (TL, non-coder) resolves disagreements; each resolution is logged with the rule applied.
6. **Robustness check (v2.2, extended v2.3):** two current cloud-specific documents (`v2/coding/robustness.csv`), BSI C5:2026 (RF-01; English version, published 7 Apr 2026) and ISO/IEC 27017:2026 (RF-02; published Jul 2026), both before the search cut-off, are coded by both coders on D2–D6 with the same rules. It is **not** a principal framework and does not enter the gap rule (§8). It is reported separately: for each gap, whether RF-01 or RF-02 reaches M3 on that dimension (the gap is then qualified) or not (the gap is confirmed). Calibration remains on its predecessor C5:2020; this overlap is reported as a limitation of the check.
7. **Framework versions (v2.2):** each framework is coded in the version current at the search cut-off (30 Nov 2026), as listed in `frameworks.csv`. Cells coded on an earlier version are re-checked against the current version before agreement is computed.

## 10. Change log

| Version | Date | Change | By |
|---|---|---|---|
| v2.0-draft | 2026-10-20 | Initial draft from v1 audit (A01–A17) | Drafted for TL |
| v2.0-draft | 2026-11-24 | §9.2–9.3: split double coding (frameworks + 30 % random sample); coders C1 = SHK-A, C2 = SS (v1 coder, safeguards in v2/README §1); TL adjudicates as non-coder | TL |
| v2.0-draft | 2026-12-14 | §9.1: two-step calibration (C2 + adjudicator in Dec, C1 in Jan); C2 codes the principal frameworks before C1 | TL |
| **v2.0** | 2026-12-15 | Frozen for calibration and coding. §9.1: joint calibration on 15 Dec on BSI C5 (C2 asynchronously if absent); SS review comments to follow as v2.1 | TL |
| **v2.1** | 2026-12-16 | From SS's framework-coding notes: §6 PDF page = file position; non-PDF locator (tab / control ID / row); source edition and provenance recorded per normative document; §4.3 R-D4 (supplier controls: allocation G3 / agreement G2 / risk only G1); R-G3a: listed document only, numbered control statement counts as verifiable criterion. Cells already coded are re-checked against v2.1 | TL |
| v2.1 | 2026-12-16 | Coders: C3 = WA (volunteer) is second framework coder with C2; C1 (SHK-A) optional third coder. Principal frameworks coded without joint calibration (written guidance v2.1 instead); reported as deviation | TL |
| **v2.2** | 2026-12-16 | Version check of all frameworks against the search cut-off: FW-03 updated to CCM v4.1 (released 27 Jan 2026, supersedes v4.0.13); FW-01 edition incl. Amd 1:2024; FW-02 NIST CSWP 29 unchanged. §9.6 robustness check on BSI C5:2026 (RF-01), outside the gap rule; §9.7 version rule | TL |
| **v2.3** | 2026-12-17 | §9.6: ISO/IEC 27017:2026 (cloud-specific ISO code of practice) added as robustness framework RF-02; FW-01 licensed copy obtained via IU Nautos; FW-03 file version 4.1.1 | TL |
| **v2.4** | 2026-12-26 | Protocol amendment A1. §2: cells only for frameworks and primary ST1 studies; ST2 and REVIEW as mini records (§7b). §3: protection mechanisms not coded (academic studies only). §7: attributes A (AI-object / AI-tool) and X (aspect outside D2–D6). §8: gap rule counts primary studies only; SRQ4 from M3/E cells; ST2 triangulation. §9.2: random sample from primary studies. **No effect on framework cells:** checked against the coding forms received so far (C2 frameworks and robustness, 2026-12-26); forms received later are checked on arrival; no coded framework cell is a protection mechanism in the sense of §3. | TL |
