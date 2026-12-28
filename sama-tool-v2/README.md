**English** · [العربية](README_AR.md)

# SAMA Cyber Security Framework Self-Assessment Tool · v2.0

A simpler, new version of my [SAMA CSF tool](../sama-tool/). It follows how a self-assessment actually runs in a bank: management assesses each control, internal audit reviews it, the owner responds to gaps, then SAMA reviews.

<img src="screenshot.png" alt="Cover and summary of the SAMA CSF self-assessment tool v2.0">

## Open

- **[Open the web view](https://raseel-almutairi.github.io/portfolio/sama-tool-v2/)** · the sample data, read-only

## Download

- **[⬇ Blank Excel tool](https://github.com/Raseel-Almutairi/portfolio/raw/main/sama-tool-v2/SAMA_CSF_Self_Assessment_Blank.xlsx)** · ready to use
- **[⬇ Sample Excel file](https://github.com/Raseel-Almutairi/portfolio/raw/main/sama-tool-v2/SAMA_CSF_Self_Assessment_Sample.xlsx)** · same tool with sample data

## The file

| Sheet | What it holds |
|---|---|
| Cover | Title, version and links to the sheets |
| 1. Self-Assessment | 329 control items with SAMA's official text. Management enters the level (0 to 5), the justification, then the evidence. Internal audit enters Satisfactory or Evidence not sufficient, the gap found, and its own level if different. |
| 2. Gaps | The result of each control against the required level. For each gap the owner has about one week to respond, with more evidence or a corrective action plan with a target date and priority (P1 to P3). After the submission, SAMA's level and observation are entered and answered the same way. |
| 3. Summary | Four numbers (controls, at the required level, gaps, %), a chart of the 32 subdomains by status, and one table with the current and required level of each subdomain. |

## Rating rules

- Rating uses SAMA's maturity model (Table 1): levels 0 to 5, cumulative. The required level is 3. For a bank it is 4 in 3.3.14 to 3.3.17 (Event, Incident, Threat and Vulnerability Management).
- For an organization that is not a bank, 3.2.3, 3.3.12 and 3.3.13 do not apply (section 1.4).
- A control without a justification or evidence is a gap and counts as level 0.
- Evidence not sufficient with no level from internal audit counts as below the required level.
- The level used is SAMA's if entered, otherwise internal audit's, otherwise management's.
- A subdomain's current level is the lowest level among its controls.

## What changed from v1

- Assessed per control item (329), not per subdomain (32).
- The level is entered directly, with a justification column and a separate evidence column.
- Internal audit and SAMA review stages were added.
- 4 sheets instead of 7. The email, escalation and risk acceptance features were removed to keep it simple.

Full list: [CHANGELOG.md](CHANGELOG.md). Version 1 stays available in [sama-tool](../sama-tool/).

## Notes

- The control text is taken from the SAMA Cyber Security Framework (v1.0, May 2017). SAMA's questionnaire is not published, so the items come from splitting each control consideration into its a, b, c parts.
- The review stages follow the process described to me by a banking GRC practitioner. The response period, priorities and layout are my own design, not SAMA's.
- `src/build.py` builds both Excel files and `src/build_web.py` builds the web page: `python build.py && python build_web.py`.

**Disclaimer:** a personal initiative for learning and practice. It does not represent SAMA or any organization, and the sample data is fictional.
