**English** · [العربية](README_AR.md)

# SAMA Cyber Security Framework Maturity Self-Assessment Tool

> A newer version is available: **[v2.0](../sama-tool-v2/)**, assessed per control item with internal audit and SAMA review stages. This page describes version 1.

A self-assessment of the 32 subdomains of the SAMA Cyber Security Framework (v1.0), built on SAMA's own maturity model: each subdomain gets a level from 0 to 5, and the minimum required is level 3.

**[Open the web demo](https://raseel-almutairi.github.io/portfolio/sama-tool/)** · sample data, display only

## Download

- **[⬇ Download the blank Excel tool](https://github.com/Raseel-Almutairi/portfolio/raw/main/sama-tool/SAMA_CSF_Assessment_Blank.xlsx)** · ready to use
- **[⬇ Download the sample Excel file](https://github.com/Raseel-Almutairi/portfolio/raw/main/sama-tool/SAMA_CSF_Assessment_Sample.xlsx)** · same tool with sample data, to see how it works

Other files in this folder: `index.html` (the web demo), `src/` (data source and build scripts: `python build.py` builds everything, `python tests.py` runs the tests) and `CHANGELOG.md`.

## How it works

1. **SAMA Framework:** the framework, the 4 domains, the maturity model (Table 1) and what level 3 requires (policy, standard, procedure).
2. **Controls & Evidence:** the principle, objective and control considerations of each subdomain in SAMA's official text, with the evidence to look for.
3. **Assessment:** 14 Yes / No criteria per subdomain, from Table 1 and section 2.4, each answer with its evidence. The level is calculated automatically: a subdomain reaches a level only when all its criteria and all lower-level criteria are met.
4. **Action Plan:** every "No" up to level 3 becomes an action, linked to its control considerations, with an owner, priority, closure evidence, three-stage escalation, a ready-to-send email and a risk acceptance path.
5. **Summary:** average maturity, subdomains at level 3+, open and overdue actions and their escalation stages, and a report status (Ready for approval / NOT READY).

## Calculation rules

- The target for each subdomain is level 3 (SAMA's minimum). In Excel it can be raised to 4 or 5 in sheet 3 (column H of the subdomain header); unmet higher-level criteria then become actions too.
- Organization type is set in cell J1 of sheet 3: "Bank" or "Other member organization". For a bank, the target is at least level 4 in subdomains 3.3.14, 3.3.15, 3.3.16 and 3.3.17, as SAMA requires level 4 there for banks ([SAMA circular 298140000067](https://rulebook.sama.gov.sa/en/node/5472)). The sample uses "Other member organization".
- The report is not "Ready for approval" while any answer has no evidence or note.
- A subdomain is "Not assessed" until all 14 criteria are answered, and it is not counted in the average.
- In Excel, an action's status, target date and escalation are entered in sheet 3 next to the criterion itself (columns I to M) and shown in sheet 4, so they stay with their action even if answers change.
- Closing an action does not change the answer or the level. A closed action shows "Re-assess" until the criterion is assessed again with evidence.
- Risk Accepted does not mean the criterion is met; the target date is the acceptance expiry date.
- All dates are calculated from one assessment date (as of date). The sample data is fixed on 18 November 2026; in Excel it is cell AB29 in sheet 4 (if empty, today's date is used).
- Excel lists reject invalid values, and any invalid pasted value is flagged in the data quality line at the top of the summary.

## Privacy

The tool collects no data. The web page makes no network requests, and the Excel file runs on the user's device and sends nothing.

## Notes

- Principles, objectives, control considerations and Table 1 are taken from the SAMA Cyber Security Framework document (v1.0, May 2017).
- SAMA's official questionnaire is not published, so the assessment criteria are built from Table 1 and section 2.4, and the source of each criterion is shown in the tool.
- The required evidence, escalation stages and the days between escalations are my own design, not from SAMA.

**Disclaimer:** this tool is a personal initiative and does not replace SAMA's assessment. SAMA's published documents are the reference.
