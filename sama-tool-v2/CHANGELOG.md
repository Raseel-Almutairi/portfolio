# Changelog: SAMA CSF Self-Assessment tool v2

## v2.0.4 (2027-01-02)

- New warm palette in the Excel file and the web view: cream background, dark brown headers, gold lines and copper accents. Status colors (green, amber, red) are unchanged. The web view opens in light mode.

## v2.0.3 (2026-12-29)

- Gaps sheet is now the SAMA stage only, and shows gaps only (a filter hides controls that meet the required level): result, SAMA level, SAMA observation, SAMA response deadline, then the response (supporting evidence, or a corrective plan with date and priority) and the status. Internal audit stays in the Self-Assessment sheet as an independent check before the submission.

## v2.0.2 (2026-12-29)

- The required level is fixed: 3 for all controls and 4 for 3.3.14 to 3.3.17. The organization type choice (Bank / Other) and the Not applicable status were removed.
- Sample data: every one of the 329 controls has its own short topic (English and Arabic), justification and evidence, kept in `src/controls_sample.py`. Internal audit notes, SAMA observations and corrective plans refer to the control and its evidence, with an owner and target date.

## v2.0.1 (2026-12-29)

- Sample data: each subdomain now has realistic, specific evidence (named documents with version and approval date, implementation records, the KPI report, and for level 4 the KRI dashboard and effectiveness review) and a justification that refers to them. Kept in `src/evidence.py`.
- Web view: each evidence document shows on its own line.

## v2.0 (2026-12-28)

A new tool, built from scratch after feedback from a banking GRC practitioner. Version 1 (v1.6) stays in [sama-tool](../sama-tool/).

### Method

- **Per control item:** 329 items (the a, b, c parts of SAMA's 149 control considerations), instead of 32 subdomains with 14 Yes / No criteria each.
- **Level entered directly** from 0 to 5 (SAMA Table 1), with the justification first and the evidence in a separate column.
- **Missing justification or evidence** makes the control a gap, counted as level 0.
- **Required level** is 3, and 4 in 3.3.14 to 3.3.17.

### Review stages

1. Self-assessment by management.
2. Internal audit: Satisfactory, or Evidence not sufficient with the gap found and its own level if different.
3. The owner responds within about one week: more evidence (internal audit re-reviews), or a corrective action plan with a target date and priority P1 to P3.
4. SAMA: level and observation, answered the same way.

### Layout

- 4 sheets: Cover, Self-Assessment, Gaps, Summary. Bilingual headers (English and Arabic).
- Result labels compare the level with the required level: Meets required level, 1 level below, 2+ levels below, No justification, No evidence, Evidence not sufficient.
- Summary: four numbers, one chart of subdomains by status, and one table of the 32 subdomains.

### Removed from v1

- Yes / No criteria, the generated action plan, emails, escalation stages and risk acceptance.
- The v1 web page views (framework, controls, action plan).

### Web view

- `index.html`: a read-only view of the sample file with the summary, the self-assessment, the gaps and how it works. Built from the Excel file by `src/build_web.py`.
