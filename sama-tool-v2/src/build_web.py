"""Builds ../index.html (a read-only web view of the sample file). Run after build.py."""
import json, os, datetime
import sys
from openpyxl import load_workbook
HERE = os.path.dirname(os.path.abspath(__file__))
X = os.path.join(HERE, "..", "SAMA_CSF_Self_Assessment_Sample.xlsx")
sys.path.insert(0, HERE)
from controls_sample import C as CS
wb = load_workbook(X, data_only=True)
sa, gp, sm = wb["1. Self-Assessment"], wb["2. Gaps"], wb["3. Summary"]

def v(c):
    x = c.value
    if isinstance(x, datetime.datetime): return x.strftime("%d %b %Y")
    return "" if x is None else x

items = []
for r in range(6, sa.max_row + 1):
    if not isinstance(sa.cell(r, 3).value, (int, float)): continue
    items.append(dict(no=v(sa.cell(r, 1)), text=v(sa.cell(r, 2)), req=v(sa.cell(r, 3)), lvl=v(sa.cell(r, 4)),
        why=v(sa.cell(r, 5)), ev=v(sa.cell(r, 6)), ia=v(sa.cell(r, 7)).split(" · ")[0] if v(sa.cell(r, 7)) else "",
        ial=v(sa.cell(r, 8)), gap=v(sa.cell(r, 9)), sid=v(sa.cell(r, 11)), dom=v(sa.cell(r, 12)),
        after=v(gp.cell(r, 4)), res=v(gp.cell(r, 5)), sama=v(gp.cell(r, 6)), obs=v(gp.cell(r, 7)), due=v(gp.cell(r, 8)), resp=v(gp.cell(r, 9)),
        plan=v(gp.cell(r, 10)), pri=v(gp.cell(r, 11)), st=v(gp.cell(r, 12))))
    t = CS.get(items[-1]["no"]); items[-1]["ten"], items[-1]["tar"] = (t[0], t[1]) if t else ("", "")
assert len(items) == 329, len(items)
subs = []
for r in range(31, 31 + 32):
    subs.append(dict(id=v(sm.cell(r, 1)), name=v(sm.cell(r, 2)), n=v(sm.cell(r, 3)), met=v(sm.cell(r, 4)), gaps=v(sm.cell(r, 5)),
                     cur=v(sm.cell(r, 6)), req=v(sm.cell(r, 7)), st=v(sm.cell(r, 8))))
assert subs[0]["id"] == "3.1.1" and subs[-1]["id"], subs[:1]
DOMS = []
for it in items:
    if it["dom"] not in DOMS: DOMS.append(it["dom"])
data = json.dumps(dict(items=items, subs=subs, doms=DOMS), ensure_ascii=False).replace("</", "<\\/")
css = open(os.path.join(HERE, "web.css"), encoding="utf-8").read().replace("<style>", "").replace("</style>", "")
extra = """
.k4{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px}
.donut{display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:center}
@media (max-width:640px){.donut{grid-template-columns:1fr;justify-items:center}}
.leg{display:grid;gap:8px;width:100%} .leg div{display:flex;justify-content:space-between;gap:10px;border:1px solid var(--line);border-radius:8px;padding:8px 12px}
.leg i{display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:8px}
.st.G{color:var(--good);background:rgba(79,191,131,.13)} .st.A{color:var(--warn);background:rgba(227,163,59,.13)}
.st.R{color:var(--bad);background:rgba(226,97,91,.13)} .st.X{color:var(--muted);background:rgba(110,110,110,.2)}
.flow{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:10px;counter-reset:s}
.flow div{border:1px solid var(--line);border-radius:10px;padding:12px;background:var(--panel2)}
.flow b{display:block;margin-bottom:4px} .flow b::before{counter-increment:s;content:counter(s) ". ";color:var(--accent)}
.flow p{margin:0;color:var(--muted);font-size:13px}
td.t{min-width:260px;white-space:pre-line} td.w{min-width:200px;white-space:pre-line}
.dl{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px} .dl a{border:1px solid var(--line);border-radius:999px;padding:4px 12px;text-decoration:none;font-size:13px}
.cnt{color:var(--muted);font-size:12.5px;margin:0 0 8px}
:root{--bg:#1E160D;--panel:#2A1F13;--panel2:#33261A;--line:#4A3826;--ink:#F3EADB;--muted:#C2AD8F;--accent:#D9955E;--na:#7D6B55}
:root[data-theme="light"]{--bg:#F7F1E6;--panel:#FFFFFF;--panel2:#FBF6EC;--line:#E3D6C0;--ink:#3B2A17;--muted:#7A6348;--accent:#A85F2C;--na:#9A8A74}
:root[data-theme="light"] h1{color:#5A3E1B}
:root[data-theme="light"] tr.g td{background:#F3EADB}
:root[data-theme="light"] .tabs a[aria-current="page"]{color:#5A3E1B}
.tp{font-family:-apple-system,"Segoe UI",system-ui,sans-serif;font-weight:600;font-size:12.5px;color:var(--accent);margin-top:4px;white-space:normal;min-width:140px;line-height:1.4}
.evi{margin:0 0 6px;padding-left:8px;border-left:2px solid var(--line)} .evi.fo{border:0;padding:0;color:var(--muted);font-family:var(--mono);font-size:12px}
h1 .ar{display:block;font-size:.8em;margin-top:4px;text-align:left}
.tabs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));overflow:visible;gap:0}
.tabs a{display:flex;flex-direction:column;align-items:center;text-align:center;white-space:normal;padding:10px 6px;line-height:1.3}
.tabs a small{font-size:12px;margin-top:2px}
.cards{display:none;gap:10px}
.card{border:1px solid var(--line);border-radius:10px;padding:12px;background:var(--panel2);display:grid;gap:8px}
.card .top{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}
.card .top b{font-family:var(--mono);font-size:14px}
.card .meta{display:flex;gap:6px;flex-wrap:wrap;font-size:12.5px;color:var(--muted)}
.card .meta span{border:1px solid var(--line);border-radius:999px;padding:1px 8px}
.card p{margin:0;font-size:13.5px;white-space:pre-line}
.card .f{font-size:13px;white-space:pre-line} .card .f em{display:block;font-style:normal;color:var(--muted);font-size:12px;margin-bottom:1px}
.more{font:inherit;font-size:13px;color:var(--ink);background:transparent;border:1px solid var(--line);border-radius:999px;padding:6px 14px;cursor:pointer;justify-self:center}
@media (max-width:640px){.tabs{grid-template-columns:repeat(2,minmax(0,1fr))}
 .tw.big{display:none} .cards{display:grid}
 .subtab th:nth-child(3),.subtab td:nth-child(3),.subtab th:nth-child(4),.subtab td:nth-child(4),.subtab th:nth-child(5),.subtab td:nth-child(5),.subtab th:nth-child(7),.subtab td:nth-child(7){display:none}
 .subtab th:nth-child(6){font-size:0} .subtab th:nth-child(6)::after{content:"Level";font-size:12px}
 .subtab .st{white-space:normal;border-radius:8px} .subtab th,.subtab td{padding:8px 6px} .subtab td:nth-child(8){min-width:96px} .ph h2{font-size:15px} .k4{grid-template-columns:repeat(2,minmax(0,1fr))} .kpi b{font-size:22px}}
"""
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SAMA CSF Self-Assessment Tool v2.0</title>
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<style>{css}{extra}</style>
</head>
<body>
<main class="wrap">
<header>
  <div class="eyebrow">Personal GRC Project · Raseel Almutairi · v2.0</div>
  <h1>SAMA Cyber Security Framework Self-Assessment<span class="ar" dir="rtl" lang="ar">التقييم الذاتي لإطار ساما للأمن السيبراني</span></h1>
  <p class="sub">Each of the 329 control items is rated with SAMA's maturity model (level 0 to 5) and compared with the required level. GRC assesses, internal audit checks before the submission, SAMA reviews with observations and a deadline, and the bank responds.</p>
  <div class="note">Personal initiative · sample data only</div>
  <button type="button" class="themebtn" id="themebtn" aria-label="Switch light or dark mode">Light mode</button>
  <div class="dl"><a href="SAMA_CSF_Self_Assessment_Blank.xlsx">⬇ Blank Excel tool</a><a href="SAMA_CSF_Self_Assessment_Sample.xlsx">⬇ Sample Excel file</a><a href="../sama-tool/">Version 1</a></div>
</header>
<script>
(function(){{ var b=document.getElementById("themebtn"), root=document.documentElement;
 function set(t){{ root.dataset.theme=t; b.textContent=t==="light"?"Dark mode":"Light mode"; b.setAttribute("aria-pressed",t==="light"); }}
 var saved=null; try{{ saved=localStorage.getItem("sama-theme"); }}catch(e){{}}
 set(saved==="dark"?"dark":"light");
 b.addEventListener("click",function(){{ var t=root.dataset.theme==="light"?"dark":"light"; set(t); try{{ localStorage.setItem("sama-theme",t); }}catch(e){{}} }});
}})();
</script>
<nav class="tabs" aria-label="Views">
  <a href="#how">How it works<small dir="rtl" lang="ar">طريقة العمل</small></a><a href="#assessment">1. Self-Assessment<small dir="rtl" lang="ar">التقييم الذاتي</small></a><a href="#gaps">2. Gaps<small dir="rtl" lang="ar">الفجوات</small></a><a href="#summary">3. Summary<small dir="rtl" lang="ar">الملخص</small></a>
</nav>

<section class="view" id="v-summary">
  <div class="k4" id="cards"></div>
  <div class="panel"><div class="ph"><h2>Subdomains by status · المجالات الفرعية حسب الحالة</h2><p>A subdomain meets the required level only when all of its controls do</p></div>
    <div class="donut"><svg viewBox="0 0 42 42" width="190" height="190" role="img" id="dn"></svg><div class="leg" id="leg"></div></div></div>
  <div class="panel"><div class="ph"><h2>Details by subdomain · التفاصيل حسب المجال الفرعي</h2><p>Current level = the lowest level among its controls</p></div>
    <div class="tw" style="max-height:none"><table class="subtab"><thead><tr><th>ID</th><th>Subdomain</th><th>Controls</th><th>At required level</th><th>Gaps</th><th>Current level</th><th>Required</th><th>Status</th></tr></thead><tbody id="subt"></tbody></table></div></div>
</section>

<section class="view" id="v-assessment">
  <div class="panel"><div class="ph"><h2>Self-assessment and internal audit · التقييم الذاتي والمراجعة الداخلية</h2><p>Level · justification · evidence, then the internal audit result</p></div>
    <div class="filters" id="fd" role="group" aria-label="Filter by domain"></div>
    <div class="filters" id="fi" role="group" aria-label="Filter by internal audit result" style="margin-top:8px"></div>
    <p class="cnt" id="ca" aria-live="polite"></p>
    <div class="cards" id="acards"></div><div class="tw big"><table><thead><tr><th>Control</th><th>Requirement</th><th>Required</th><th>Level</th><th>Justification</th><th>Evidence</th><th>Internal audit</th><th>Gap found</th></tr></thead><tbody id="at"></tbody></table></div></div>
</section>

<section class="view" id="v-gaps">
  <div class="panel"><div class="ph"><h2>Gaps: SAMA review · الفجوات: مراجعة ساما</h2><p>SAMA writes its observation and a deadline. Respond with supporting evidence, or a corrective plan with a date and priority</p></div>
    <div class="filters" id="fp" role="group" aria-label="Filter by priority"></div>
    <p class="cnt" id="cg" aria-live="polite"></p>
    <div class="cards" id="gcards"></div><div class="tw big"><table><thead><tr><th>Control</th><th>Requirement</th><th>Required</th><th>Submitted level</th><th>Result</th><th>SAMA observation</th><th>SAMA deadline</th><th>Response: evidence</th><th>Corrective plan</th><th>Priority</th><th>Status</th></tr></thead><tbody id="gt"></tbody></table></div></div>
</section>

<section class="view" id="v-how">
  <div class="panel"><div class="ph"><h2>The review process · مراحل المراجعة</h2></div>
    <div class="flow">
      <div><b>Self-assessment</b><p>Management sets the level (0 to 5), writes why it deserves it, then links the evidence.</p></div>
      <div><b>Internal audit</b><p>Before the submission, an independent check: Satisfactory, or Evidence not sufficient with the gap found. GRC fixes the evidence or level.</p></div>
      <div><b>SAMA review</b><p>SAMA reviews the submission and writes its observation on each gap, its level if lower, and a deadline.</p></div>
      <div><b>Response</b><p>By SAMA\'s deadline: supporting evidence, or if there is none, a corrective plan with a target date and priority (P1 to P3).</p></div>
    </div></div>
  <div class="panel"><div class="ph"><h2>Maturity levels (SAMA Table 1) · مستويات النضج</h2><p>Cumulative: a level counts only when every lower level is met</p></div>
    <div class="tw" style="max-height:none"><table><tbody>
      <tr><td class="m">0</td><td>Non-existent · غير موجود</td></tr><tr><td class="m">1</td><td>Ad-hoc · عشوائي</td></tr>
      <tr><td class="m">2</td><td>Repeatable but informal · متكرر غير رسمي</td></tr><tr><td class="m">3</td><td>Structured and formalized: approved policy, standards and procedures, demonstrable, monitored, with KPIs · منظم وموثق</td></tr>
      <tr><td class="m">4</td><td>Managed and measurable: adds KRIs with thresholds and effectiveness measurement · مُدار وقابل للقياس</td></tr><tr><td class="m">5</td><td>Adaptive: continuous improvement · متكيّف</td></tr>
    </tbody></table></div></div>
  <div class="panel"><div class="ph"><h2>Rating rules · قواعد التقييم</h2></div>
    <ul class="list">
      <li>The required level is fixed: <b>3</b> for all controls, the minimum set in SAMA CSF section 2.4, and <b>4</b> in 3.3.14 to 3.3.17 (Event, Incident, Threat and Vulnerability Management), following banking practice for detection and response. Level 4 for these four is not written in the published framework.</li>
      <li>A control without a justification or evidence is a gap and counts as level 0.</li>
      <li>The level used is SAMA's if entered, otherwise internal audit's, otherwise management's.</li>
    </ul>
    <p style="margin:10px 0 0;color:var(--muted)">Source: SAMA Cyber Security Framework v1.0 (May 2017). The items come from splitting each control consideration into its a, b, c parts. The response period, priorities and layout are my own design, not SAMA's.</p></div>
</section>

<footer><div>Personal initiative for learning and practice. It does not represent SAMA or any organization. Sample data is fictional.</div><div>Raseel Almutairi · Cybersecurity GRC Specialist</div></footer>
</main>
<script>
const D={data};
const $=s=>document.querySelector(s);
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}})[c]);
const cls=r=>{{r=String(r);return r.startsWith("✓")?"G":r.startsWith("▲")?"A":r.startsWith("✗")?"R":"X"}};
const evl=t=>String(t||"").split("\\n").map(l=>`<div class="evi${{l.startsWith("Folder")?" fo":""}}">${{esc(l)}}</div>`).join("");
const tp=x=>x.ten?`<div class="tp">${{esc(x.ten)}} · <span dir="rtl" lang="ar">${{esc(x.tar)}}</span></div>`:"";
const tag=r=>r?`<span class="st ${{cls(r)}}">${{esc(r)}}</span>`:"";
const I=D.items, S=D.subs;
const res=I.filter(x=>x.res), met=res.filter(x=>cls(x.res)==="G").length, gaps=res.filter(x=>"AR".includes(cls(x.res))).length;
$("#cards").innerHTML=[["Controls · عدد الضوابط",I.length,""],["At required level · وصلت المطلوب",met,"c-good"],["Gaps · الفجوات",gaps,"c-bad"],["At required level % · النسبة",Math.round(met/res.length*100)+"%","c-acc"]]
 .map(([k,n,c])=>`<div class="kpi"><span>${{k}}</span><b class="${{c}}">${{n}}</b></div>`).join("");
const groups=[["G","Meets required level · وصل المطلوب","var(--good)"],["A","1 level below · أقل بمستوى","var(--warn)"],["R","2+ levels below · أقل بمستويين أو أكثر","var(--bad)"]];
let off=25, arcs="";
const counts=groups.map(g=>S.filter(s=>cls(s.st)===g[0]).length);
groups.forEach((g,i)=>{{const p=counts[i]/S.length*100; if(p>0) arcs+=`<circle cx="21" cy="21" r="15.9" fill="none" stroke="${{g[2]}}" stroke-width="6" stroke-dasharray="${{p}} ${{100-p}}" stroke-dashoffset="${{off}}"></circle>`; off-=p;}});
$("#dn").innerHTML=arcs+`<text x="21" y="22" text-anchor="middle" font-size="7" font-weight="700" fill="currentColor">${{counts[0]}}/${{S.length}}</text><text x="21" y="27.5" text-anchor="middle" font-size="3" fill="currentColor">at required level</text>`;
$("#dn").setAttribute("aria-label",groups.map((g,i)=>g[1].split(" · ")[0]+": "+counts[i]).join(", "));
$("#leg").innerHTML=groups.map((g,i)=>`<div><span><i style="background:${{g[2]}}"></i>${{g[1]}}</span><b>${{counts[i]}}</b></div>`).join("");
$("#subt").innerHTML=S.map(s=>`<tr><td class="m">${{s.id}}</td><td>${{esc(s.name)}}</td><td class="m">${{s.n}}</td><td class="m">${{s.met}}</td><td class="m">${{s.gaps}}</td><td class="m">${{s.cur}}</td><td class="m">${{s.req}}</td><td>${{tag(s.st)}}</td></tr>`).join("");
function chips(el,items,get,set,cb){{el.innerHTML=items.map(([v,t])=>`<button class="chip" type="button" data-v="${{v}}" aria-pressed="${{get()===v}}">${{t}}</button>`).join("");el.onclick=e=>{{const b=e.target.closest("button");if(!b)return;set(b.dataset.v);el.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed",x.dataset.v===b.dataset.v));cb()}}}}
let fd="all", fi="all", fp="all";
function ra(){{const a=I.filter(x=>(fd==="all"||x.dom===fd)&&(fi==="all"||(fi==="no"?x.ia.startsWith("Evidence"):x.ia.startsWith("Satisfactory"))));
 $("#ca").textContent=a.length+" of "+I.length+" controls";
 $("#at").innerHTML=a.map(x=>`<tr><td class="m">${{esc(x.no)}}${{tp(x)}}</td><td class="t">${{esc(x.text)}}</td><td class="m">${{x.req}}</td><td class="m">${{x.lvl}}</td><td class="w">${{x.why?esc(x.why):'<span class="st R">No justification</span>'}}</td><td class="w">${{evl(x.ev)}}</td><td>${{x.ia?`<span class="st ${{x.ia.startsWith("Satisfactory")?"G":"R"}}">${{esc(x.ia)}}</span>`:""}}${{x.ial!==""?` <span class="m">level ${{x.ial}}</span>`:""}}</td><td class="w">${{esc(x.gap)}}</td></tr>`).join("");}}
function rg(){{const a=I.filter(x=>"AR".includes(cls(x.res))&&(fp==="all"||(fp==="none"?!x.pri:x.pri===fp)));
 $("#cg").textContent=a.length+" gaps";
 $("#gt").innerHTML=a.map(x=>`<tr><td class="m">${{esc(x.no)}}${{tp(x)}}</td><td class="t">${{esc(x.text)}}</td><td class="m">${{x.req}}</td><td class="m">${{x.after}}</td><td>${{tag(x.res)}}</td><td class="w">${{esc(x.obs)}}${{x.sama!==""?" (SAMA level "+x.sama+")":""}}</td><td class="m">${{esc(x.due)}}</td><td class="w">${{esc(x.resp)}}</td><td class="w">${{esc(x.plan)}}</td><td>${{x.pri?`<span class="st ${{x.pri==="P1"?"R":x.pri==="P2"?"A":"X"}}">${{x.pri}}</span>`:""}}</td><td class="w">${{esc(x.st)}}</td></tr>`).join("");}}
chips($("#fd"),[["all","All domains"],...D.doms.map(d=>[d,d])],()=>fd,v=>{{fd=v;al=LIM}},()=>ra());
chips($("#fi"),[["all","All"],["ok","Satisfactory"],["no","Evidence not sufficient"]],()=>fi,v=>{{fi=v;al=LIM}},()=>ra());
chips($("#fp"),[["all","All"],["P1","P1"],["P2","P2"],["P3","P3"],["none","No plan yet"]],()=>fp,v=>{{fp=v;gl=LIM}},()=>rg());
const F=(k,v)=>v===""||v==null?"":`<div class="f"><em>${{k}}</em>${{esc(v)}}</div>`;
const LIM=30; let al=LIM, gl=LIM;
function acard(x){{return `<div class="card"><div class="top"><b>${{esc(x.no)}}</b>${{tag(x.res)}}</div>${{tp(x)}}
 <div class="meta"><span>Required ${{x.req}}</span><span>Level ${{x.lvl}}</span>${{x.ial!==""?`<span>Audit level ${{x.ial}}</span>`:""}}</div>
 <p>${{esc(x.text)}}</p>${{x.why?F("Justification · التبرير",x.why):'<div class="f"><em>Justification · التبرير</em><span class="st R">No justification</span></div>'}}${{x.ev?`<div class="f"><em>Evidence · الأدلة</em>${{evl(x.ev)}}</div>`:""}}
 ${{x.ia?`<div class="f"><em>Internal audit · المراجعة الداخلية</em><span class="st ${{x.ia.startsWith("Satisfactory")?"G":"R"}}">${{esc(x.ia)}}</span></div>`:""}}${{F("Gap found · الفجوة",x.gap)}}</div>`}}
function gcard(x){{return `<div class="card"><div class="top"><b>${{esc(x.no)}}</b>${{tag(x.res)}}</div>${{tp(x)}}<p>${{esc(x.text)}}</p>
 <div class="meta"><span>Required ${{x.req}}</span><span>Submitted ${{x.after}}</span>${{x.sama!==""?`<span>SAMA level ${{x.sama}}</span>`:""}}${{x.pri?`<span class="st ${{x.pri==="P1"?"R":x.pri==="P2"?"A":"X"}}">${{x.pri}}</span>`:""}}${{x.due?`<span>SAMA deadline ${{esc(x.due)}}</span>`:""}}</div>
 ${{F("SAMA observation · ملاحظة ساما",x.obs)}}${{F("Response: evidence · الرد بالأدلة",x.resp)}}${{F("Corrective plan · الخطة التصحيحية",x.plan)}}${{F("Status · الحالة",x.st)}}</div>`}}
function more(list,n,id,fn,inc){{const el=$(id);el.innerHTML=list.slice(0,n).map(fn).join("")+(list.length>n?`<button type="button" class="more">Show more (${{list.length-n}} left)</button>`:"");const b=el.querySelector(".more");if(b)b.onclick=inc}}
const _ra=ra, _rg=rg;
ra=function(){{_ra();const a=I.filter(x=>(fd==="all"||x.dom===fd)&&(fi==="all"||(fi==="no"?x.ia.startsWith("Evidence"):x.ia.startsWith("Satisfactory"))));more(a,al,"#acards",acard,()=>{{al+=LIM;ra()}})}};
rg=function(){{_rg();const a=I.filter(x=>"AR".includes(cls(x.res))&&(fp==="all"||(fp==="none"?!x.pri:x.pri===fp)));more(a,gl,"#gcards",gcard,()=>{{gl+=LIM;rg()}})}};
ra(); rg();
const V=["how","assessment","gaps","summary"];
function show(){{const h=location.hash.replace("#","");const v=V.includes(h)?h:"how";V.forEach(x=>$("#v-"+x).classList.toggle("on",x===v));document.querySelectorAll(".tabs a").forEach(a=>a.setAttribute("aria-current",a.getAttribute("href")==="#"+v?"page":"false"))}}
window.addEventListener("hashchange",show);show();
</script>
</body>
</html>
"""
open(os.path.join(HERE, "..", "index.html"), "w", encoding="utf-8").write(html)
print("index.html", len(html), "items", len(items), "subs", len(subs))
