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

The blank template and the sample file have the same sheets. The sample is filled with my fictional 2026–2027 program so you can see how each sheet looks when it's complete.

| Sheet | What it is for | In the sample |
|---|---|---|
| Overview | Program indicators (calculated), document details and the file contents | Nova Tech, 2027 |
| Tracking Dashboard | Completion rate, overdue and upcoming activities, status breakdown, progress by quarter and by channel, and ECC coverage. All formulas, nothing to type | 27 of 46 completed, 4 overdue |
| Annual Plan | Your activities for the year: quarter, month, date, channel, audience, owner, expected indicator, status, completion date, evidence link, notes and ECC control | 46 activities |
| Previous Year Archive | Last year's delivered activities, to compare and build on. In the sample it's called *2026 Archive* | 31 activities from 2026 |
| ECC Alignment | Each control in 1-9 and 1-10, how the program meets it, the linked activities (counted automatically) and the evidence to keep | 13 of 13 covered |
| Content Library | The 13 awareness channels: purpose, best use, size, indicator and owner | Ready to use |
| Workshop Topics | Topics and objectives of the 4 specialized workshops, named as in the NCA guide | Ready to use |
| Indicators | Impact indicators with targets, previous year vs current year | 2026 vs 2027 results |
| Awareness Survey | 5 questions about past awareness, for the start and end of the year | Ready to use |

The Excel file works on its own for tracking, with no code: status dropdowns, status colors and ECC coverage calculated by formulas.

## Automation (full version)

- A daily trigger checks upcoming activities.
- Seven days before each activity, the ready awareness content is emailed to Internal Communications with design specifications and a delivery date. They only design it.
- Each request is logged so it is never sent twice.
- The awareness survey is built in Google Forms from the survey sheet in one click.
- Phishing campaigns stay confidential: no details and no design requests.
- Access is by key: view for management, full control for the admin.

## How to use it

There are two ways, and it is **the same file** for both. Start in Excel and move to the platform later, or the other way round: nothing changes in the file.

| | Option 1 · Excel only | Option 2 · The platform |
|---|---|---|
| What you need | Excel or Google Sheets | A Google account |
| Code | None | Copy two files, no coding |
| What you get | A full tracking file | The file plus a live dashboard to share |
| Setup time | 5 minutes | About 15 minutes |

### Option 1 · Excel only (no code)

**1. Get the file**

Download the [blank template](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Blank_EN.xlsx) ([Arabic](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Blank_AR.xlsx)). To see a filled example first, open the [sample file](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Sample_EN.xlsx).

**2. Fill in the cover (Overview)**

Replace the text in brackets: organization name, document number, classification, prepared by and approved by. The indicators at the top (activities, channels, workshops, ECC coverage) calculate themselves.

**3. Build the plan (Annual Plan)**

Add one row per activity:

| Column | What to enter | Example |
|---|---|---|
| Quarter / Month | From the dropdown | Q1 · January |
| Date | The planned date. For activities with no date, write *Ongoing all year*. For phishing campaigns, write *Confidential · no prior notice* | 19/01/2027 |
| Title | The awareness topic | Managing passwords securely |
| Awareness type | From the dropdown (13 channels) | Email newsletter |
| Target audience · Owner | Who it is for and who delivers it | All employees · Cybersecurity |
| Expected indicator | How you measure success | Open rate ≥ 60% |
| Status | From the dropdown | New |
| ECC control | The control the activity meets | 1-10-3-1 |

Tip: use the Content Library sheet to choose the right channel. It gives the purpose, best use, size and indicator for each one.

**4. Track during the year**

- Change the **Status** from the dropdown: New → In progress → Completed. Use Postponed or Cancelled when needed. Each status gets its own color.
- When an activity is completed, enter the **Completion date**, add the **Reference link** to the evidence and write a short **Note**.
- **Keep an evidence folder.** Create one folder (Google Drive or SharePoint) with a subfolder for each quarter, and save in it the proof of each activity: the published content, a screenshot of the email or screen, the attendance list, the survey results or the review report. Paste the link of each file or subfolder in the *Reference link* column. This is what the auditor asks for under ECC.
- An activity is **overdue** when its planned date has passed and it is not completed, postponed or cancelled. It turns **red** in the plan automatically. Check these first every week.
- Open the **Tracking Dashboard** to see the completion rate, overdue and upcoming activities, and progress by quarter and channel. It uses today's date automatically.

**5. Check ECC coverage**

The ECC Alignment sheet counts the activities linked to each control from the *ECC control* column. A control shows **Covered** as soon as one activity is linked to it, and a dash until then. The *Expected outputs* column tells you which evidence to keep for the audit.

**6. Measure impact**

- Send the **Awareness Survey** (5 questions) at the start and end of the year.
- Record the results in the **Indicators** sheet: previous year vs current year.
- At year end, copy the delivered activities to the **Previous Year Archive** sheet so you can compare and build on them next year.

### Option 2 · Build the same platform (Google Apps Script)

The platform reads the Arabic Excel file and ignores the Tracking Dashboard sheet, so the two work side by side. In Google Sheets the dashboard numbers work, but the colored bars do not show. Edit the file freely (activities, dates, statuses and notes), but keep the sheet names and column titles as they are so the platform can read them.

**1. Prepare the sheet**

1. Download the Arabic file ([blank](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Blank_AR.xlsx) or [sample](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Sample_AR.xlsx)).
2. Upload it to Google Drive, right-click it and choose **Open with → Google Sheets**.
3. Choose **File → Save as Google Sheets**. The platform cannot read the .xlsx file itself.

**2. Add the code**

1. In the Google Sheet, open **Extensions → Apps Script**.
2. Delete everything in `Code.gs` and paste the content of [`apps-script/Code.gs`](apps-script/Code.gs).
3. Click **+ → HTML**, name the file `Index` and paste the content of [`apps-script/Index.html`](apps-script/Index.html).
4. Press **Ctrl + S**.

If you opened Apps Script from the sheet as above, the code finds the sheet by itself. If you created a separate project, replace `PUT_YOUR_SHEET_ID_HERE` in `Code.gs` with the sheet ID: the part of its link between `/d/` and `/edit`.

**3. Publish it**

1. Click **Deploy → New deployment**, click ⚙️ and choose **Web app**.
2. Execute as: **Me**. Who has access: **Anyone** (visitors open it without signing in), or **Anyone with a Google account**.
3. Click **Deploy**, approve the permission (it only reads your spreadsheets) and copy the web app link that ends with `/exec`.
4. Open the link in a private window to check that it works without signing in.

**4. Update it**

- **Data:** any change in the sheet appears after you press **Refresh** in the platform. No redeploy needed.
- **Code:** after changing the code, go to **Deploy → Manage deployments → ✏️**, choose **New version** and click **Deploy**. The link stays the same.
- Keep one active deployment and archive the old ones. An archived link stops working.

**5. Show the evidence**

The platform shows an **Evidence** button next to an activity only when its *Reference link* cell has a link that starts with `https://`. So the evidence folder must be online:

1. Create an evidence folder in Google Drive, with a subfolder for each quarter.
2. Save the proof of each activity in it.
3. Share the folder with the people who will open the platform: click **Share** and choose *Anyone in your organization with the link* (or specific people). If they can't open the folder, the button opens a page asking for access.
4. Copy the link of each file or subfolder and paste it in the *Reference link* column of the activity.

**6. Make it yours**

The dashboard and activities come from the sheet. A few things are written in `Index.html`, so change them for your organization:

| What | Where in `Index.html` |
|---|---|
| Today's date and demo content | `DEMO_TODAY` is set to 1 October 2027 for the demo, which also shows sample evidence and notes. Set it to `''` to use the real date: evidence then comes only from the *Reference link* column and notes only from the sheet |
| Archive year and activities | `ARCDATA` and the year buttons |
| Impact, Automation and About pages | The sections `id="impact"`, `id="automation"` and `id="about"` |
| Name and links | The About page and the footer of the side menu |

**Common problems**

| Problem | Fix |
|---|---|
| The page stays empty or shows an error | The code can't reach the sheet. Open Apps Script from the sheet itself, or set `SHEET_ID` |
| Changes don't appear | You deployed without choosing **New version** |
| Visitors are asked to sign in | Set *Who has access* to **Anyone** |
| Some fields are empty | A sheet or column was renamed. Use the names in the template |
| No Evidence button | The *Reference link* cell is empty or doesn't start with `https://` |
| The Evidence button asks for access | Share the evidence folder with the viewers |

> This is the display-only version. It reads the sheet and sends nothing. Automatic emails, Google Forms and triggers are in the full version, which is not published.

## Technologies

Google Apps Script · Google Sheets · Google Forms · HTML / CSS / JavaScript · NCA ECC

> All data is fictional, for a hypothetical organization (Nova Tech). The impact figures are illustrative. This is a personal initiative and does not replace the NCA's own assessments.
