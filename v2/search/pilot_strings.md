# Pilot search strings (EBSCO), prepared 2026-11-30

Run each string in the EBSCO advanced search **exactly as written** (paste into
one box). Copy the string *as executed* from the EBSCO search history into
`v2/protocol/search_iterations.csv`. If EBSCO rejects a syntax element (e.g. the
proximity operator `N10`), do not rewrite it: note the error and continue with
the next string.

**Filters for all runs (protocol §1, decided 2026-11-30):** publication date
2020-01-01 to today **only**. No peer-reviewed, language or source-type
limiters: the indexing check showed they remove conference papers (see
`search_iterations.csv`, CHK runs). Note the total hit count (top of the list)
and the unique count (end of the list). Record the active EBSCO
collections/databases on the search date.

**Export:** all results as **CSV** (in batches if EBSCO limits the export).
Save as `v2/search/exports/<run ID>.csv` (`_part1`, `_part2`, … for batches).
Run ID format: `2026-MM-DD_EBSCO_<variant>`.

---

## 0. CHK — indexing check (run first, ~2 minutes)

Tests whether EBSCO indexes the 14 gold-set papers at all. If papers are missing
here, no search string can find them, and a second database is needed
(protocol §4.5). Export the hits too (`<date>_EBSCO_CHK.csv`).

```
TI "Data security and governance in multi-cloud computing" OR TI "Cloud security frameworks" OR TI "Security issues in multi-cloud" OR TI "comparative analysis of trends in cybersecurity risk assessment" OR TI "Privacy-preserving identity and access management in multiple" OR TI "Security and privacy in multi-cloud and hybrid" OR TI "Continuous auditing and threat detection in multi-cloud" OR TI "Trust management frameworks in multi-cloud environment" OR TI "An analysis of cloud security frameworks" OR TI "Standards for cloud risk assessments" OR TI "Information security risk assessment methods in cloud" OR TI "Defending the distributed skies" OR TI "Complex regulatory compliance challenges in a multi-cloud"
```
(13 phrases for 14 papers: GS-02 and GS-15 share the phrase "Cloud security frameworks".)

---

## Stream 1 (multi-cloud governance)

**ST1-V1 — baseline (protocol §3 V1)**
```
( TI ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) OR AB ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) OR SU ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) ) AND ( TI ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) OR AB ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) OR SU ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) )
```

**ST1-V1b — recall check for the excluded terms (protocol §3 V1b)**
Same as ST1-V1, with `OR "access control" OR IAM OR authentication` added inside
each of the three facet-B brackets (TI, AB, SU).

**ST1-V2 — higher precision (protocol §3 V2)**
```
( TI ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) AND ( TI ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) OR AB ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) ) ) OR AB ( ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) N10 ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) )
```

---

## Stream 2 (framework comparisons in a cloud context)

**ST2-a — as registered in protocol §2a**
```
( TI cloud OR AB cloud ) AND ( TI ( "ISO 27001" OR "ISO/IEC 27001" OR "NIST CSF" OR "Cybersecurity Framework" OR "Cloud Controls Matrix" OR "security framework*" OR "governance framework*" ) OR AB ( "ISO 27001" OR "ISO/IEC 27001" OR "NIST CSF" OR "Cybersecurity Framework" OR "Cloud Controls Matrix" OR "security framework*" OR "governance framework*" ) ) AND ( TI ( compar* OR mapping OR benchmark* OR "gap analysis" OR coverage ) OR AB ( compar* OR mapping OR benchmark* OR "gap analysis" OR coverage ) )
```

**ST2-b — narrower comparison block (title only)**
Same as ST2-a, but the last bracket restricted to the title:
`… AND TI ( compar* OR mapping OR benchmark* OR "gap analysis" OR coverage OR review )`

---

Variant V3 (framework anchor, protocol §3) is not run: its terms (`CSA`,
`framework*`, `standard*`) add almost no precision.

Missed gold papers are analysed after the runs; any synonym added because of a
miss is logged as a new iteration (protocol §4.5).


---

## Iteration 2 (after the pilot analysis, 2026-11-30, protocol §4.5)

All missed gold papers were absent from the raw exports (string misses, not filter losses).
GS-15 is not indexed in EBSCO (CHK). The terms below are added because of named misses.

**ST1-V1c**: ST1-V1 plus `security` in the **title** part of facet B only (miss: GS-03,
"Security issues in multi-cloud", no governance term in TI/AB/SU).
```
( TI ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) OR AB ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) OR SU ( multi-cloud OR multicloud OR "multi cloud" OR cross-cloud OR "cross cloud" OR inter-cloud OR intercloud OR "cloud federation" OR "federated cloud*" OR "multiple cloud provider*" OR "multiple cloud service provider*" OR "heterogeneous cloud*" OR "hybrid multi-cloud" ) ) AND ( TI ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" OR security ) OR AB ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) OR SU ( governance OR compliance OR accountab* OR oversight OR "policy enforcement" OR "policy as code" OR "policy-as-code" OR "policy management" OR guardrail* OR "configuration drift" OR "shared responsibilit*" OR "responsibility model" OR "key management" OR "security posture" OR CSPM OR "posture management" OR "security monitoring" OR "identity federation" OR "federated identit*" OR "identity management" OR "identity and access management" OR "single sign-on" ) )
```

**ST2-c**: ST2-a plus named standards and risk-assessment terms in facet B and plural-standards
phrases in facet C; `review` in the title only (misses: GS-16 ISO 27001 risk assessment across
"standards and guidelines"; GS-21 ISO27005/COBIT risk assessment methods). GS-04 has no
"cloud" in its title, abstract or subject terms and was removed from the recall denominator
(not eligible, TL 2026-11-30, protocol §4.1).
```
( TI cloud OR AB cloud ) AND ( TI ( "ISO 27001" OR "ISO/IEC 27001" OR ISO27001 OR "NIST CSF" OR "Cybersecurity Framework" OR "Cloud Controls Matrix" OR "security framework*" OR "governance framework*" OR "ISO 27002" OR "ISO/IEC 27002" OR "ISO 27005" OR "ISO/IEC 27005" OR ISO27005 OR "ISO 27017" OR "ISO 27018" OR "NIST SP 800*" OR COBIT OR "CSA STAR" OR "BSI C5" OR FedRAMP OR "SOC 2" OR "security standard*" OR "compliance framework*" OR "control framework*" OR "risk assessment method*" OR "risk assessment framework*" ) OR AB ( "ISO 27001" OR "ISO/IEC 27001" OR ISO27001 OR "NIST CSF" OR "Cybersecurity Framework" OR "Cloud Controls Matrix" OR "security framework*" OR "governance framework*" OR "ISO 27002" OR "ISO/IEC 27002" OR "ISO 27005" OR "ISO/IEC 27005" OR ISO27005 OR "ISO 27017" OR "ISO 27018" OR "NIST SP 800*" OR COBIT OR "CSA STAR" OR "BSI C5" OR FedRAMP OR "SOC 2" OR "security standard*" OR "compliance framework*" OR "control framework*" OR "risk assessment method*" OR "risk assessment framework*" ) ) AND ( TI ( compar* OR mapping OR benchmark* OR "gap analysis" OR coverage OR "standards and guidelines" OR "standards and frameworks" OR "frameworks and standards" OR review ) OR AB ( compar* OR mapping OR benchmark* OR "gap analysis" OR coverage OR "standards and guidelines" OR "standards and frameworks" OR "frameworks and standards" ) )
```
