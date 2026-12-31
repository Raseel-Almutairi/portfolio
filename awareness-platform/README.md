**English** · [العربية](README_AR.md)

# Cybersecurity Awareness Program Platform

A platform I designed and built to plan, run and track an annual cybersecurity awareness program. The plan lives in Google Sheets, and a Google Apps Script web app turns it into a live dashboard with progress, overdue items, evidence, impact indicators and alignment with the NCA Essential Cybersecurity Controls (ECC 1-9 and 1-10).

I delivered the 2026 awareness plan (31 activities) in line with ECC and tracked it manually. In 2027 I expanded the program to 46 activities across 13 channels and built this platform to automate the follow-up.

<img src="screenshot.png" alt="Executive dashboard of the cybersecurity awareness platform">

## Open

- **[Open the platform](https://script.google.com/macros/s/AKfycby3lLdRTb29v6zFnUgfbYE7cDZ3LTwllojizCbyyhN3W9yUTNHNDWLeX6JfvQvmTbQklg/exec)** · built and running on Google Apps Script, reading the plan live from Google Sheets · sample data, Arabic and English

## Download

- **[⬇ Blank Excel template (English)](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Blank_EN.xlsx)** · **[Arabic](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Blank_AR.xlsx)**
- **[⬇ Sample Excel file (English)](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Sample_EN.xlsx)** · **[Arabic](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Sample_AR.xlsx)**

## The platform

| Page | What it shows |
|---|---|
| Executive dashboard | Progress, planned, in progress, completed and postponed activities, upcoming and overdue items, ECC coverage (13/13) and the latest achievements |
| Activities | The full plan by month, with search, type filter and a detail view for each activity: dates, audience, evidence, notes and the design request |
| Impact | 2026 vs 2027 indicators: phishing click rate, reporting rate, awareness survey score, training completion, on-time delivery and follow-up hours |
| Automation | How the automation works, a sample design request with ready content, and the survey generated in Google Forms |
| About | My role, the project journey and the technologies used |
| 2026 archive | The fully delivered 2026 plan grouped by channel |

## The Excel file

| Sheet | What it holds |
|---|---|
| Overview | Program indicators, document details and the file contents |
| Annual Plan | 46 activities with quarter, month, date, channel, audience, owner, expected indicator, status, completion date, evidence, notes and ECC control |
| 2026 Archive | The 31 activities delivered in 2026 |
| ECC Alignment | Each control in 1-9 and 1-10, how the program meets it, the linked activities and the expected evidence |
| Content Library | The 13 awareness channels: purpose, best use, size, indicator and owner |
| Workshop Topics | Topics and objectives of the 4 specialized workshops, named as in the NCA guide |
| Indicators | Impact indicators with targets and 2026 vs 2027 results |
| Awareness Survey | 5 survey questions about past awareness |

The Excel file works on its own for tracking, with no code: status dropdowns, status colors and ECC coverage calculated by formulas.

## Automation (full version)

- A daily trigger checks upcoming activities.
- Seven days before each activity, the ready awareness content is emailed to Internal Communications with design specifications and a delivery date. They only design it.
- Each request is logged so it is never sent twice.
- The awareness survey is built in Google Forms from the survey sheet in one click.
- Phishing campaigns stay confidential: no details and no design requests.
- Access is by key: view for management, full control for the admin.

## How to use it

There are two ways to use the template:

**Option 1 · Excel only (no code)**

1. Download the blank Excel template (English or Arabic).
2. Open it in Excel or Google Sheets.
3. Fill in the Annual Plan: activities, dates, channels, audiences and owners.
4. Update the status of each activity from the dropdown as you go. Colors and ECC coverage update automatically.

**Option 2 · Build the same platform (Google Apps Script)**

The [`apps-script`](apps-script/) folder holds the platform code (display-only version: it only reads the sheet, with no email, Drive or Forms access). Edit the Excel freely: activities, dates, statuses and notes. Keep the sheet and column names so the platform can read them.

1. Upload the Arabic Excel file (blank or sample) to Google Drive and open it with Google Sheets.
2. Open Extensions → Apps Script, paste `Code.gs` and add an HTML file named `Index` with `Index.html`.
3. In `Code.gs`, replace `PUT_YOUR_SHEET_ID_HERE` with the sheet ID from its link.
4. Deploy → New deployment → Web app. Execute as: Me. Who has access: Anyone.

## Technologies

Google Apps Script · Google Sheets · Google Forms · HTML / CSS / JavaScript · NCA ECC

> All data is fictional, for a hypothetical organization (Nova Tech). The impact figures are illustrative. This is a personal initiative and does not replace the NCA's own assessments.
