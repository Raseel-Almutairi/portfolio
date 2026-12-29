"""SAMA CSF Self-Assessment tool v2.0: cover, self-assessment, gaps and summary, bilingual headers.

Usage:  python build.py            builds both files next to this folder
        python build.py OUT MODE   MODE is sample or blank
The official SAMA text is read from sheet 2 of the v1 tool (../../sama-tool)."""
import sys, re, random, datetime
import os
import openpyxl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from evidence import EV  # sample evidence per subdomain (fictional)
from controls_sample import C as CS  # sample content per control (fictional)
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.chart.shapes import GraphicalProperties

import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 3:
    for m in ("sample", "blank"):
        subprocess.run([sys.executable, __file__, os.path.join(HERE, "..", f"SAMA_CSF_Self_Assessment_{m.capitalize()}.xlsx"), m], check=True)
    sys.exit(0)
dst, mode = sys.argv[1], sys.argv[2]
SAMPLE = mode == "sample"
src = openpyxl.load_workbook(os.path.join(HERE, "..", "..", "sama-tool", "SAMA_CSF_Assessment_Sample.xlsx"))["2. Controls & Evidence"]

# ---------- control items from the official text ----------
subs, items = [], []
for r in range(4, src.max_row + 1):
    dom, sid, sname, _, cno, text, evid = [src.cell(r, c).value for c in range(1, 8)]
    if not cno: continue
    if cno.count(".") < 3:
        subs.append((dom, sid, sname)); continue
    if str(text).startswith("PRINCIPLE"): continue
    lines = text.split("\n")
    idx = [i for i, l in enumerate(lines) if re.match(r"^ {3}[a-z]\. ", l)]
    if not idx:
        items.append((sid, cno, text.strip())); continue
    stem = "\n".join(lines[:idx[0]]).strip()
    for k, i in enumerate(idx):
        end = idx[k + 1] if k + 1 < len(idx) else len(lines)
        block = "\n".join(l.strip() for l in lines[i:end])
        items.append((sid, f"{cno} {lines[i].strip()[0]}", f"{stem}\n{block}"))
BANK4 = ["3.3.14", "3.3.15", "3.3.16", "3.3.17"]
DOMS = ["Leadership & Governance", "Risk Management & Compliance", "Operations & Technology", "Third Party"]
DOM_AR = {"Leadership & Governance": "القيادة والحوكمة", "Risk Management & Compliance": "إدارة المخاطر والامتثال",
          "Operations & Technology": "العمليات والتقنية", "Third Party": "الأطراف الثالثة"}

# ---------- style ----------
F = "Arial"
fnt = lambda sz=10, b=False, c="1A1A1A": Font(name=F, size=sz, bold=b, color=c)
fill = lambda h: PatternFill("solid", fgColor=h)
NAVY, BLUE, BAND = fill("0B1524"), fill("1F3A68"), fill("E8EEF7")
INPUT, CALC = fill("FFF8E1"), fill("F4F4F4")
GREEN, AMBER, RED = fill("C6EFCE"), fill("FFEB9C"), fill("FFC7CE")
thin = Side(style="thin", color="D0D0D0"); BOX = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")
MID = Alignment(wrap_text=True, vertical="center", horizontal="center")

def banner(ws, last, title, line_en, line_ar):
    ws.sheet_view.showGridLines = False
    for row, text, f, h in ((1, title, fnt(15, True, "FFFFFF"), 34), (2, line_en, fnt(10, False, "333333"), 30), (3, line_ar, fnt(10, False, "333333"), 30)):
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=last)
        c = ws.cell(row, 1, text); c.font = f
        c.alignment = Alignment(vertical="center", wrap_text=True, horizontal="right" if row == 3 else "left", readingOrder=2 if row == 3 else 1)
        ws.row_dimensions[row].height = h
        if row == 1:
            for k in range(1, last + 1): ws.cell(1, k).fill = NAVY

wb = openpyxl.Workbook()
asw = wb.active; asw.title = "1. Self-Assessment"
gw = wb.create_sheet("2. Gaps")
sm = wb.create_sheet("3. Summary")
SM = "'3. Summary'"; SA = "'1. Self-Assessment'"

IAOK, IANO = "Satisfactory · مرضي", "Evidence not sufficient · الدليل غير كافٍ"
sa_cols = [("Control No.", "رقم الضابط", 12), ("Requirement (official SAMA text)", "المتطلب (نص ساما الرسمي)", 58),
           ("Required level", "المستوى المطلوب", 12), ("Your level (0-5)", "مستواكم", 11),
           ("Justification: why you deserve this level", "التبرير: ليش تستحقون هذا المستوى", 40), ("Evidence", "الأدلة", 34),
           ("Internal audit result", "نتيجة المراجعة الداخلية", 18), ("Internal audit level (if different)", "مستوى المراجعة الداخلية (إذا يختلف)", 14),
           ("Internal audit: gap found", "المراجعة الداخلية: الفجوة", 30)]
g_cols = [("Control No.", "رقم الضابط", 12), ("Requirement", "المتطلب", 40), ("Required level", "المستوى المطلوب", 11),
          ("Level submitted to SAMA", "المستوى المرسل لساما", 13), ("Result", "النتيجة", 17),
          ("SAMA level", "مستوى ساما", 10), ("SAMA observation", "ملاحظة ساما", 34), ("SAMA response deadline", "مهلة ساما للرد", 13),
          ("Your response: supporting evidence", "ردكم: الأدلة الداعمة", 32), ("Corrective action plan and target date", "الخطة التصحيحية والتاريخ", 34),
          ("Priority", "الأولوية", 9), ("Status", "الحالة", 24)]
banner(asw, len(sa_cols), "1. Self-Assessment · التقييم الذاتي",
       "Management fills its level (0 to 5), the justification and the evidence. Level 3 needs a KPI, level 4 needs a KPI and a KRI. Before the submission to SAMA, internal audit reviews each control independently: Satisfactory, or Evidence not sufficient with the gap found (and its level if different). GRC then fixes the evidence or the level here.",
       "الإدارة تعبّي مستواها (من ٠ إلى ٥) والتبرير والأدلة. المستوى ٣ يحتاج KPI، والمستوى ٤ يحتاج KPI و KRI. وقبل التسليم لساما، المراجعة الداخلية تراجع كل ضابط بشكل مستقل: مرضي، أو الدليل غير كافٍ مع كتابة الفجوة (ومستواها إذا يختلف). وبعدها الحوكمة تصلح الدليل أو المستوى هنا.")
banner(gw, len(g_cols), "2. Gaps: SAMA review · الفجوات: مراجعة ساما",
       "Only gaps are shown (the filter on Result hides controls that meet the required level; use Data > Reapply after changes). SAMA reviews the submission, writes its observation, and its level if lower, and sets a deadline. By the deadline, respond with supporting evidence, or if you have none, a corrective action plan with a target date and priority (P1 high risk, closed first · P2 medium · P3 low).",
       "يطلع هنا الفجوات بس (الفلتر على عمود النتيجة يخفي الضوابط اللي وصلت المطلوب، وبعد أي تعديل اضغطوا Data ثم Reapply). ساما تراجع التسليم، وتكتب ملاحظتها، ومستواها إذا أقل، وتحدد مهلة للرد. وقبل المهلة تردون بالأدلة الداعمة، وإذا ما عندكم أدلة تكتبون خطة تصحيحية بتاريخ وأولوية (P1 خطر عالي ويتقفل أول · P2 متوسط · P3 منخفض).")
asw.merge_cells(start_row=4, start_column=1, end_row=4, end_column=len(sa_cols))
c = asw.cell(4, 1, "SAMA maturity levels · مستويات ساما:   0 Non-existent · غير موجود   |   1 Ad-hoc · عشوائي   |   2 Repeatable but informal · متكرر غير رسمي   |   3 Structured and formalized · منظم وموثق (KPI)   |   4 Managed and measurable · مُدار وقابل للقياس (KRI)   |   5 Adaptive · متكيّف")
c.font = fnt(10, True, "1F3A68"); c.fill = BAND; c.alignment = Alignment(vertical="center", wrap_text=True); asw.row_dimensions[4].height = 26
gw.row_dimensions[2].height = 62; gw.row_dimensions[3].height = 62
HR = 5
for ws, cl in ((asw, sa_cols), (gw, g_cols)):
    for i, (en, ar, w) in enumerate(cl, start=1):
        c = ws.cell(HR, i, f"{en}\n{ar}"); c.font = fnt(10, True, "FFFFFF"); c.fill = BLUE; c.alignment = MID; c.border = BOX
        ws.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w
    ws.row_dimensions[HR].height = 48
for k in (6, 7, 8): gw.cell(HR, k).fill = fill("0B6E4F")   # SAMA stage
for c_ in ("K", "L"): asw.column_dimensions[c_].hidden = True   # helpers: subdomain ID, domain
gw.column_dimensions["M"].hidden = True                          # helper: final maturity level
random.seed(11)
r = HR + 1
band_has_gap, band_row = {}, {}
for dom, sid, sname in subs:
    band_row[sid] = r
    for ws, ncol in ((asw, len(sa_cols)), (gw, len(g_cols))):
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=ncol)
        c = ws.cell(r, 1, f"{sid}  {sname}  ·  {dom}  ·  {DOM_AR[dom]}"); c.font = fnt(10.5, True, "1F3A68")
        c.alignment = Alignment(vertical="center")
        for k in range(1, ncol + 1): ws.cell(r, k).fill = BAND; ws.cell(r, k).border = BOX
        ws.row_dimensions[r].height = 22
    r += 1
    for idx, (s_id, cno, text) in enumerate([x for x in items if x[0] == sid]):
        asw.cell(r, 1, cno); asw.cell(r, 2, text)
        asw.cell(r, 3, f'=IF(OR(K{r}="3.3.14",K{r}="3.3.15",K{r}="3.3.16",K{r}="3.3.17"),4,3)')
        asw.cell(r, 11, sid); asw.cell(r, 12, dom)
        gw.cell(r, 1, f"={SA}!A{r}"); gw.cell(r, 2, f"={SA}!B{r}"); gw.cell(r, 3, f"={SA}!C{r}")
        gw.cell(r, 4, f'=IF({SA}!D{r}="","",IF({SA}!H{r}<>"",{SA}!H{r},{SA}!D{r}))')
        LV = f'IF(F{r}<>"",F{r},D{r})'
        NOK = f'AND(F{r}="",{SA}!H{r}="",LEFT({SA}!G{r},8)="Evidence")'
        gw.cell(r, 5, f'=IF(D{r}="","",IF({SA}!E{r}="","✗  No justification",IF({SA}!F{r}="","✗  No evidence",IF({LV}<=C{r}-2,"✗  2+ levels below",IF({LV}=C{r}-1,"▲  1 level below",IF({NOK},"✗  Evidence not sufficient","✓  Meets required level"))))))')
        gw.cell(r, 12, f'=IF(OR(E{r}="",LEFT(E{r},1)="✓"),"",IF(J{r}<>"","Corrective plan in place",IF(I{r}<>"","Evidence submitted: SAMA to re-review",IF(AND(ISNUMBER(H{r}),H{r}<TODAY()),"No response by SAMA\'s deadline: corrective plan required","Respond to SAMA: evidence or a corrective plan"))))')
        gw.cell(r, 13, f'=IF(E{r}="","",IF(OR({SA}!E{r}="",{SA}!F{r}=""),0,IF({NOK},MIN({LV},C{r}-1),{LV})))')
        if SAMPLE:
            req = 4 if sid in BANK4 else 3
            lvl = (4 if random.random() < 0.5 else 3) if sid in BANK4 else (2 if random.random() < 0.06 else (4 if random.random() < 0.06 else 3))
            asw.cell(r, 4, lvl)
            doc, impls, kpi, kri = EV[sid]
            impl = impls[sum(map(ord, cno)) % 2]
            short = doc.split(" (")[0]
            topic, _, proof, docs = CS[cno]
            owner = {"3.1": "CISO office", "3.2": "Cyber risk and compliance", "3.3": "IT and cyber security operations", "3.4": "Procurement and third party risk"}[sid[:3]]
            if True:
                P = proof[0].upper() + proof[1:]
                why = {2: f"Level 2: {P}, but it is not yet written in an approved document, so it cannot be level 3.",
                       3: f"Level 3: {P}. This is formally approved, applied in practice, and reported to the committee every quarter.",
                       4: f"Level 4: {P}. Beyond level 3, it is measured with a KRI against a set threshold, and the 2026 effectiveness review confirmed it works."}[lvl]
                ev = {2: "\n".join([f"Draft {short}, not approved yet", docs[-1]]),
                      3: "\n".join(docs + [f"Quarterly KPI report, Q3 2026: {kpi}"]),
                      4: "\n".join(docs + [f"Quarterly KPI report, Q3 2026: {kpi}", f"KRI dashboard with trend, Q1 to Q3 2026: {kri}", "Effectiveness review report 2026"])}[lvl]
            else:
                why = {2: f"Level 2: the work is done the same way each time and {impl[0].lower() + impl[1:]} exist, but the {short} is still a draft and not approved, so it cannot be level 3.",
                       3: f"Level 3: the {short} is approved, and {impl[0].lower() + impl[1:]} show it is applied. The KPI ({kpi}) is reported to the cyber security committee every quarter.",
                       4: f"Level 4: everything in level 3, plus the KRI ({kri}) is tracked against its threshold with a quarterly trend report, and the 2026 effectiveness review was completed."}[lvl]
                ev = {2: f"Draft {short}, not approved yet\n{impl}",
                      3: f"{doc}\n{impl}\nQuarterly KPI report, Q3 2026: {kpi}",
                      4: f"{doc}\n{impl}\nQuarterly KPI report, Q3 2026: {kpi}\nKRI dashboard with trend, Q1 to Q3 2026: {kri}\nEffectiveness review report 2026"}[lvl]
            random.random()  # keeps the sample sequence stable
            blank = (sid, idx) in (("3.3.10", 2), ("3.4.3", 4))   # two controls not filled in yet
            if blank:
                why = None
            else:
                asw.cell(r, 6, f"{ev}\nFolder: \\\\GRC\\SAMA\\{sid}\\{cno.replace(' ', '')}")
            asw.cell(r, 5, why)
            ia = None
            if blank:
                asw.cell(r, 7, IANO); asw.cell(r, 9, "No justification or evidence submitted.")
            if not blank and lvl >= 3 and random.random() < 0.1:
                ia = lvl - 1
                asw.cell(r, 7, IANO)
                if random.random() < 0.8: asw.cell(r, 8, ia)
                notes = [f'Only the Q3 2026 KPI report was provided; Q1 and Q2 are missing for "{topic}".',
                         f"{docs[0]} was provided without the signature page or approval date.",
                         f"{docs[-1]}: only Q3 2026 records were provided, not the full year."]
                if lvl == 4: notes.append(f'No KRI trend report was provided for "{topic}".')
                asw.cell(r, 9, random.choice(notes))
            elif not blank:
                asw.cell(r, 7, IAOK)
            h_set = ia is not None and asw.cell(r, 8).value is not None
            sub_lvl = ia if h_set else lvl
            note = asw.cell(r, 9).value
            nok = ia is not None and not h_set
            fin = sub_lvl
            if not blank and not nok and fin >= req and random.random() < 0.06:
                fin = fin - 1
                gw.cell(r, 6, fin)
                obs = random.choice([f"{docs[0]}: the approval is not shown in committee minutes, so level {sub_lvl} is not supported.",
                                     f"{docs[-1]}: the latest records are older than 12 months, so level {sub_lvl} is not supported."])
            elif blank:
                obs = "No justification or evidence was submitted for this control."
            elif nok:
                obs = f"Evidence is not sufficient: {note}"
            elif ia is not None:
                obs = f"The evidence supports level {sub_lvl} only. {note}"
            elif fin < req:
                obs = (f'Level 3 only for "{topic}": no KRI with an approved threshold and no effectiveness review were provided. Level 4 needs both.'
                       if req == 4 and fin == 3 else
                       f'Level {fin} only for "{topic}": {docs[0][0].lower() + docs[0][1:] if docs[0][:2].islower() else docs[0]} is not formally approved yet. Level {req} needs it approved, applied and monitored.')
            else:
                obs = None
            gap = blank or nok or fin < req
            if gap:
                gw.cell(r, 7, obs)
                gw.cell(r, 8, random.choice([datetime.datetime(2026, 12, 20), datetime.datetime(2027, 1, 15), datetime.datetime(2027, 1, 31)]))
                if (ia is not None or nok) and random.random() < 0.4:
                    gw.cell(r, 9, f"Signed {docs[0]} and the Q1 and Q2 2026 KPI reports attached.\nFolder: \\\\GRC\\SAMA\\Response\\{cno.replace(' ', '')}")
                elif random.random() < 0.75:
                    gw.cell(r, 10, random.choice([f"Get {docs[0]} signed and approved by the committee · Owner: {owner} · 2027-02-28",
                                                  f'Start quarterly KPI reporting for "{topic}" · Owner: {owner} · 2027-03-31',
                                                  f'Define a KRI with an approved threshold for "{topic}" · Owner: {owner} · 2027-04-30',
                                                  f"Extend {docs[-1][0].lower() + docs[-1][1:]} to all systems in scope · Owner: {owner} · 2027-05-31"]))
                    gw.cell(r, 11, "P1" if (sid in BANK4 and random.random() < 0.4) or fin <= req - 2 else random.choice(["P2", "P2", "P3"]))
                band_has_gap[sid] = True
            else:
                gw.row_dimensions[r].hidden = True
        for k in range(1, len(sa_cols) + 1):
            c = asw.cell(r, k); c.border = BOX; c.font = fnt(9.5, k == 1)
            c.alignment = MID if k in (1, 3, 4, 7, 8) else WRAP
            if k in (4, 5, 6): c.fill = INPUT
            elif k in (7, 8, 9): c.fill = fill("DDEBF7")
            elif k == 3: c.fill = CALC
        for k in range(1, len(g_cols) + 1):
            c = gw.cell(r, k); c.border = BOX; c.font = fnt(9.5, k == 1, "1A1A1A" if k > 4 else "444444")
            c.alignment = MID if k in (1, 3, 4, 5, 6, 8, 11) else WRAP
            if k in (6, 7, 8): c.fill = fill("E2F0D9")
            elif k in (9, 10, 11): c.fill = INPUT
            elif k in (3, 4, 5, 12): c.fill = CALC
        gw.cell(r, 8).number_format = "dd-mmm-yyyy"
        _lines = max(text.count("\n") + 1 + len(text) // 55, *[len(str(gw.cell(r, k).value or "")) // 40 + 1 + str(gw.cell(r, k).value or "").count("\n") for k in (7, 9, 10)])
        gw.row_dimensions[r].height = max(30, 13.5 * _lines)
        r += 1
LAST = r - 1
N = LAST
if SAMPLE:
    for sid_, br in band_row.items():
        if not band_has_gap.get(sid_): gw.row_dimensions[br].hidden = True
LVL_PROMPT = '0 Non-existent · غير موجود\n1 Ad-hoc · عشوائي\n2 Repeatable but informal · متكرر غير رسمي\n3 Structured and formalized · منظم وموثق (KPI)\n4 Managed and measurable · مُدار وقابل للقياس (KRI)\n5 Adaptive · متكيّف'
for ws, lastcol in ((asw, "I"), (gw, "L")):
    ws.freeze_panes = f"C{HR + 1}"
    ws.auto_filter.ref = f"A{HR}:{lastcol}{LAST}"
from openpyxl.worksheet.filters import FilterColumn, CustomFilter, CustomFilters
gw.auto_filter.filterColumn.append(FilterColumn(colId=4, customFilters=CustomFilters(customFilter=[CustomFilter(operator="notEqual", val="✓  Meets required level")])))
for ws, colL in ((asw, "D"), (asw, "H"), (gw, "F")):
    d = DataValidation(type="whole", operator="between", formula1="0", formula2="5", allow_blank=True,
                       error="Enter a level from 0 to 5", errorTitle="Level"); d.add(f"{colL}{HR+1}:{colL}{LAST}"); ws.add_data_validation(d)
d = DataValidation(type="list", formula1=f'"{IAOK},{IANO}"', allow_blank=True); d.add(f"G{HR+1}:G{LAST}"); asw.add_data_validation(d)
d = DataValidation(type="list", formula1='"P1,P2,P3"', allow_blank=True); d.add(f"K{HR+1}:K{LAST}"); gw.add_data_validation(d)
d = DataValidation(type="date", operator="greaterThan", formula1="36526", allow_blank=True); d.add(f"H{HR+1}:H{LAST}"); gw.add_data_validation(d)
acf = asw.conditional_formatting
acf.add(f"G{HR+1}:G{LAST}", FormulaRule(formula=[f'LEFT(G{HR+1},8)="Evidence"'], fill=RED))
acf.add(f"G{HR+1}:G{LAST}", FormulaRule(formula=[f'LEFT(G{HR+1},12)="Satisfactory"'], fill=GREEN))
cf = gw.conditional_formatting
rg = f"E{HR+1}:E{LAST}"
cf.add(rg, FormulaRule(formula=[f'LEFT(E{HR+1},1)="✓"'], fill=GREEN))
cf.add(rg, FormulaRule(formula=[f'LEFT(E{HR+1},1)="▲"'], fill=AMBER))
cf.add(rg, FormulaRule(formula=[f'LEFT(E{HR+1},1)="✗"'], fill=RED))
cf.add(f"K{HR+1}:K{LAST}", CellIsRule(operator="equal", formula=['"P1"'], fill=RED))
st = f"L{HR+1}:L{LAST}"
cf.add(st, FormulaRule(formula=[f'LEFT(L{HR+1},2)="No"'], fill=RED))
cf.add(st, FormulaRule(formula=[f'LEFT(L{HR+1},8)="Evidence"'], fill=fill("DDEBF7")))
cf.add(st, FormulaRule(formula=[f'LEFT(L{HR+1},10)="Corrective"'], fill=GREEN))
cf.add(st, FormulaRule(formula=[f'LEFT(L{HR+1},7)="Respond"'], fill=AMBER))

# =====================================================================
# Summary - number cards, one donut, one detail table
# =====================================================================
from openpyxl.chart import DoughnutChart
from openpyxl.chart.series import DataPoint
SAR = lambda colL: f"{SA}!${colL}${HR+1}:${colL}${LAST}"
GAR = lambda colL: f"'2. Gaps'!${colL}${HR+1}:${colL}${LAST}"
RES, FIN = GAR("E"), GAR("M")
G_, A_, R_, N_ = "0AAC23", "FBB315", "DC3C3D", "9AA5B1"
NAVYH = "1F3A68"
banner(sm, 8, "3. Summary · الملخص",
       "A subdomain is met only when all of its controls reach the required level (SAMA's model is cumulative).",
       "المجال الفرعي يتحقق بس إذا كل ضوابطه وصلت المستوى المطلوب (نموذج ساما تراكمي).")
for col, w in zip("ABCDEFGH", [10, 46, 12, 13, 12, 14, 12, 26]):
    sm.column_dimensions[col].width = w
sm.merge_cells("A5:H5")
c = sm.cell(5, 1, "Required level: 3 for all controls, and 4 for 3.3.14 to 3.3.17 (Event, Incident, Threat and Vulnerability Management) · المستوى المطلوب ٣ لكل الضوابط، و٤ في 3.3.14 إلى 3.3.17")
c.font = fnt(10, True, NAVYH); c.fill = BAND; c.alignment = Alignment(vertical="center", wrap_text=True, indent=1); sm.row_dimensions[5].height = 30

# detail table first (cards and donut read from it)
H0 = 30
heads = ["ID", "Subdomain · المجال الفرعي", "Controls\nعدد الضوابط", "At required level\nوصلت المطلوب", "Gaps\nالفجوات", "Current level\nالمستوى الحالي", "Required\nالمطلوب", "Status vs required level\nالحالة مقابل المطلوب"]
sm.merge_cells(start_row=H0 - 1, start_column=1, end_row=H0 - 1, end_column=8)
c = sm.cell(H0 - 1, 1, "Details by subdomain · التفاصيل حسب المجال الفرعي"); c.font = fnt(12, True, NAVYH)
for i, h in enumerate(heads, start=1):
    c = sm.cell(H0, i, h); c.font = fnt(10, True, "FFFFFF"); c.fill = BLUE; c.alignment = MID; c.border = BOX
sm.row_dimensions[H0].height = 34
rr = H0 + 1
for dname in DOMS:
    for dom, sid, sname in [x for x in subs if x[0] == dname]:
        sm.cell(rr, 1, sid); sm.cell(rr, 2, sname)
        sm.cell(rr, 3, f'=COUNTIF({SAR("K")},A{rr})')
        sm.cell(rr, 4, f'=COUNTIFS({SAR("K")},A{rr},{RES},"✓*")')
        sm.cell(rr, 5, f'=COUNTIFS({SAR("K")},A{rr},{RES},"▲*")+COUNTIFS({SAR("K")},A{rr},{RES},"✗*")')
        sm.cell(rr, 6, f'=IF(COUNTIFS({SAR("K")},A{rr},{FIN},">=0")=0,"-",_xlfn.MINIFS({FIN},{SAR("K")},A{rr}))')
        sm.cell(rr, 7, f'=IF(OR(A{rr}="3.3.14",A{rr}="3.3.15",A{rr}="3.3.16",A{rr}="3.3.17"),4,3)')
        sm.cell(rr, 8, f'=IF(F{rr}="-","Not assessed",IF(F{rr}>=G{rr},"✓  Meets required level",IF(F{rr}=G{rr}-1,"▲  1 level below","✗  2+ levels below")))')
        for k in range(1, 9):
            c = sm.cell(rr, k); c.border = BOX; c.font = fnt(10.5, k in (1, 6, 8)); c.alignment = MID if k != 2 else Alignment(vertical="center")
        sm.row_dimensions[rr].height = 22
        rr += 1
TL = rr - 1
ST = f"$H${H0+1}:$H${TL}"
scf = sm.conditional_formatting
for key, colr, ink in (("✗", R_, "FFFFFF"), ("–", N_, "FFFFFF"), ("▲", A_, "1A1A1A"), ("✓", G_, "FFFFFF")):
    scf.add(f"H{H0+1}:H{TL}", FormulaRule(formula=[f'LEFT(H{H0+1},1)="{key}"'], fill=fill(colr), font=Font(name=F, bold=True, color=ink), stopIfTrue=True))
scf.add(f"E{H0+1}:E{TL}", CellIsRule(operator="greaterThan", formula=["0"], font=Font(name=F, bold=True, color="C00000")))
sm.merge_cells(start_row=TL + 2, start_column=1, end_row=TL + 2, end_column=8)
c = sm.cell(TL + 2, 1, "Current level = the lowest level among the subdomain's controls, from 0 to 5 (SAMA CSF Table 1). A control without a justification or evidence counts as level 0; evidence not sufficient counts as below the required level.\n"
               "المستوى الحالي = أقل مستوى بين ضوابط المجال الفرعي، من ٠ إلى ٥ (جدول ١ في إطار ساما). الضابط اللي ما له تبرير أو أدلة ينحسب مستوى ٠، واللي دليله غير كافٍ ينحسب أقل من المطلوب.")
c.font = fnt(9, False, "555555"); c.alignment = WRAP; sm.row_dimensions[TL + 2].height = 36

# number cards
met_f = f'COUNTIF({RES},"✓*")'; gap_f = f'(COUNTIF({RES},"▲*")+COUNTIF({RES},"✗*"))'
cards = [("Controls", "عدد الضوابط", f'=COUNT({SAR("C")})', "F2F5FA", NAVYH),
         ("At required level", "وصلت المطلوب", f'={met_f}', "C6EFCE", "0A6B1C"),
         ("Gaps", "الفجوات", f'={gap_f}', "FFC7CE", "9C0006"),
         ("At required level %", "نسبة الوصول للمطلوب", f'=IF({met_f}+{gap_f}=0,"-",TEXT({met_f}/({met_f}+{gap_f}),"0%"))', "E8EEF7", NAVYH)]
for (en, ar, f_, bg, ink), (c1, c2) in zip(cards, [(1, 2), (3, 4), (5, 6), (7, 8)]):
    for rr_ in (7, 8):
        sm.merge_cells(start_row=rr_, start_column=c1, end_row=rr_, end_column=c2)
        for k in (c1, c2): sm.cell(rr_, k).fill = fill(bg); sm.cell(rr_, k).border = BOX
    h = sm.cell(7, c1, f"{en} · {ar}"); h.font = fnt(10, True, "444444"); h.alignment = MID
    v = sm.cell(8, c1, f_); v.font = fnt(26, True, ink); v.alignment = MID
sm.row_dimensions[7].height = 24; sm.row_dimensions[8].height = 46

# donut: subdomain status
sm.merge_cells("A10:H10")
c = sm.cell(10, 1, "Subdomains by status · المجالات الفرعية حسب الحالة"); c.font = fnt(12, True, NAVYH)
leg = [("✓  Meets required level", "وصل المطلوب", "✓", G_), ("▲  1 level below", "أقل بمستوى", "▲", A_), ("✗  2+ levels below", "أقل بمستويين أو أكثر", "✗", R_)]
for i, (en, ar, key, colr) in enumerate(leg):
    rr_ = 13 + i * 2
    a = sm.cell(rr_, 5, f"{en} · {ar}"); a.font = fnt(10, True, "FFFFFF" if key != "▲" else "1A1A1A"); a.fill = fill(colr); a.alignment = Alignment(vertical="center", indent=1)
    sm.merge_cells(start_row=rr_, start_column=5, end_row=rr_, end_column=7)
    b = sm.cell(rr_, 8, f'=COUNTIF({ST},"{key}*")'); b.font = fnt(16, True, NAVYH); b.alignment = MID; b.border = BOX
    sm.row_dimensions[rr_].height = 26
sm.cell(20, 5, f'=COUNTIF({ST},"✓*")&" of 32 subdomains at the required level · من ٣٢ مجال فرعي وصلت المطلوب"').font = fnt(10, True, NAVYH)
sm.merge_cells("E20:H20")
dn = DoughnutChart(); dn.holeSize = 55
dn.add_data(Reference(sm, min_col=8, min_row=13, max_row=17), titles_from_data=False)
dn.set_categories(Reference(sm, min_col=5, min_row=13, max_row=17))
ser = dn.series[0]
for i, colr in enumerate([G_, None, A_, None, R_]):
    if colr:
        pt = DataPoint(idx=i); pt.graphicalProperties = GraphicalProperties(solidFill=colr); pt.graphicalProperties.line.solidFill = "FFFFFF"; ser.dPt.append(pt)
ser.dLbls = DataLabelList(); ser.dLbls.showVal = True
for a_ in ("showSerName", "showCatName", "showLegendKey", "showPercent"): setattr(ser.dLbls, a_, False)
dn.legend = None; dn.title = None; dn.height = 7.2; dn.width = 9.5
sm.add_chart(dn, "A11")
sm.freeze_panes = None
for ws_ in (asw, gw, sm):
    ws_.page_setup.orientation = "landscape"; ws_.page_setup.fitToWidth = 1; ws_.page_setup.fitToHeight = 0
    ws_.sheet_properties.pageSetUpPr.fitToPage = True
# ---------- cover ----------
cv = wb.create_sheet("Cover", 0)
cv.sheet_view.showGridLines = False
for col, w in zip("ABCDE", [3, 30, 30, 30, 3]): cv.column_dimensions[col].width = w
WHITE, SOFT = fill("FFFFFF"), fill("F5F7FA")
for rr_ in range(1, 24):
    for k in range(1, 6): cv.cell(rr_, k).fill = WHITE
H = {1: 14, 2: 18, 3: 34, 4: 24, 5: 26, 6: 10, 7: 20, 8: 18, 9: 4, 10: 22, 11: 16, 12: 26, 13: 18, 14: 22, 15: 20, 16: 26, 17: 22, 18: 20, 19: 18, 20: 16, 21: 16, 22: 12}
for k_, v in H.items(): cv.row_dimensions[k_].height = v
for rr_ in range(2, 9):
    for k in range(2, 5): cv.cell(rr_, k).fill = NAVY
for k in range(2, 5): cv.cell(9, k).fill = fill("1D9E75")
for rr_ in range(19, 23):
    for k in range(2, 5): cv.cell(rr_, k).fill = SOFT
def line(row, text, f, rtl=False):
    cv.merge_cells(start_row=row, start_column=2, end_row=row, end_column=4)
    c = cv.cell(row, 2, text); c.font = f; c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True, readingOrder=2 if rtl else 1)
line(3, "SAMA Cyber Security Framework", fnt(22, True, "FFFFFF"))
line(4, "Self-Assessment Tool", fnt(15, False, "FFFFFF"))
line(5, "أداة التقييم الذاتي لإطار ساما للأمن السيبراني", fnt(14, True, "FFFFFF"), rtl=True)
line(7, "Version 2.0  ·  December 2026  ·  Based on SAMA CSF v1.0 (May 2017)", fnt(10, False, "B5D4F4"))
line(11, "Prepared by · إعداد", fnt(9.5, False, "777777"))
line(12, "Raseel Almutairi", fnt(16, True, NAVYH))
line(13, "Cybersecurity GRC Specialist", fnt(10.5, False, "444444"))
line(15, "Contents · المحتويات", fnt(11, True, NAVYH))
LINK = fill("E6F1FB"); edge = Side(style="thin", color="B5D4F4")
for k, (sheet, ar) in enumerate([("1. Self-Assessment", "التقييم الذاتي"), ("2. Gaps", "الفجوات"), ("3. Summary", "الملخص")]):
    col = 2 + k
    c = cv.cell(16, col, sheet); c.hyperlink = f"#'{sheet}'!A1"; c.font = fnt(10.5, True, "185FA5")
    c2 = cv.cell(17, col, ar); c2.hyperlink = f"#'{sheet}'!A1"; c2.font = fnt(10, False, "185FA5")
    for cc, top in ((c, True), (c2, False)):
        cc.fill = LINK; cc.alignment = MID
        cc.border = Border(left=Side(style="thin", color="FFFFFF"), right=Side(style="thin", color="FFFFFF"), top=edge if top else None, bottom=None if top else edge)
line(20, "Personal initiative for learning and practice. It does not represent SAMA or any organization." + (" Sample data is fictional." if SAMPLE else ""), fnt(8.5, False, "777777"))
line(21, "مبادرة شخصية للتعلم والتطبيق، ولا تمثل ساما أو أي جهة." + (" البيانات في النموذج افتراضية." if SAMPLE else ""), fnt(8.5, False, "777777"), rtl=True)
frame = Side(style="thin", color="0B1524")
for rr_ in range(2, 23):
    for k in range(2, 5):
        c = cv.cell(rr_, k); b0 = c.border
        c.border = Border(left=frame if k == 2 else b0.left, right=frame if k == 4 else b0.right,
                          top=frame if rr_ == 2 else b0.top, bottom=frame if rr_ == 22 else b0.bottom)
cv.sheet_properties.tabColor = "0B1524"
cv.print_area = "A1:E23"; cv.page_setup.fitToWidth = 1; cv.sheet_properties.pageSetUpPr.fitToPage = True
wb.active = 0
wb.save(dst)
print("items", N, "subdomains", len(subs))
