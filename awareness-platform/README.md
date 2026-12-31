**English** · [العربية](README_AR.md)

# Cybersecurity Awareness Program Platform

A platform I designed and built to plan and track an annual cybersecurity awareness program, aligned with the NCA Essential Cybersecurity Controls (ECC 1-9 and 1-10).

<img src="screenshot.png" alt="Cybersecurity awareness platform dashboard">

**[▶ Open the platform](https://script.google.com/macros/s/AKfycby3lLdRTb29v6zFnUgfbYE7cDZ3LTwllojizCbyyhN3W9yUTNHNDWLeX6JfvQvmTbQklg/exec)** · built on Google Apps Script · fictional data

**[⬇ Download the Excel template](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Blank_EN.xlsx)** · [Arabic](https://github.com/Raseel-Almutairi/portfolio/raw/main/awareness-platform/Awareness_Program_Blank_AR.xlsx)

---

## What it does

- Shows the completion rate, overdue and upcoming activities.
- Tracks every activity with its status, date, owner and evidence.
- Shows ECC coverage: which controls each activity meets.
- Compares impact indicators between years.
- Prepares monthly publishing and workshop requests by email, and builds the awareness survey in Google Forms.

## How to use the template

The template is one file in two languages, Arabic and English, with the same content. Pick the one you prefer.

**In Excel (no code)**

1. Download the template and fill in the **Annual Plan** sheet.
2. Update the **Status** of each activity as you go.
3. When an activity is completed, paste the evidence link in the **Reference link** column.
4. Open the **Tracking Dashboard** sheet to see the progress. Everything is calculated for you.

**With the platform (optional)**

1. Download the template **in either language**. The platform shows it in Arabic and English.
2. Upload it to Google Drive, right-click it → **Open with** → **Google Sheets**.
3. Choose **File** → **Save as Google Sheets**.
4. Add the code from the [`apps-script`](apps-script/) folder under Extensions → Apps Script.
5. Click **Deploy** → **New deployment** → **Web app**, and copy the link.

**To turn on the emails and the survey**

1. Reopen the sheet. A new **منصة التوعية** (awareness platform) menu appears.
2. Choose **تجهيز التنبيهات (مرة وحدة)** (set up alerts, once) and approve the permissions (Gmail, Google Forms and Drive). An alert settings sheet is created.
3. Fill in the settings: the Internal Communications email, the Training department email, and the sending method (**draft** to review, or **direct send**).
4. Write each item's text in the **Ready content** column of the Annual Plan. It is sent as is for design.
5. To build the survey, choose **إنشاء نموذج استبيان قياس الأثر** (create the survey form). It uses the questions in the Awareness Survey sheet.

From then on, the publishing request is prepared five days before each month starts, the workshop request fourteen days before the workshop, and the **Published** button in the email sets the activity to Completed. To check the look first, choose **معاينة طلب الشهر القادم** (preview next month's request), and the preview comes to your own email.

**To show evidence in the platform**

The platform shows an **Evidence** button next to an activity only when it has a link, so set up an evidence folder:

1. Create a Google Drive folder called “Awareness evidence”, with a subfolder for each quarter.
2. Save the proof of each activity in it: the published content, the attendance list or the report.
3. Share the folder with the people who open the platform (**Share** → *Anyone in your organization with the link*).
4. Copy the link to the evidence and paste it in the activity's **Reference link** column in the Annual Plan.

Example: the link in the sheet, then the **Evidence** button in the activity list, then **Open evidence** in the activity details.

<img src="evidence-example.png" alt="Example of evidence shown in the platform">

> The code in the `apps-script` folder is the full version itself. Sending is disabled in the demo link above, because its data is fictional.

> All data is fictional. This is a personal initiative and does not replace the NCA's own assessments.
