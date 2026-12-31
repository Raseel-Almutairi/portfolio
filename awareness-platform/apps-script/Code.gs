/**
 * منصة برنامج التوعية بالأمن السيبراني – نسخة العرض
 * تقرأ البيانات من أوراق هذا الملف فقط. لا ترسل إيميلات ولا تصل إلى Gmail أو Drive.
 */

// ضعي هنا رقم ملف الشيت (الجزء بين /d/ و /edit في رابط الشيت)
const SHEET_ID = 'PUT_YOUR_SHEET_ID_HERE';

function ss_() {
  try { const a = SpreadsheetApp.getActive(); if (a) return a; } catch (e) {}
  return SpreadsheetApp.openById(SHEET_ID);
}

const AW_SET = 'إعدادات التنبيهات';
const AW_SHEETS = [
  'نظرة عامة', 'الخطة السنوية', 'المواءمة مع ECC', 'مكتبة المحتوى', 'محاور الورش',
  'المؤشرات', 'استبيان الوعي', 'إعدادات التنبيهات'
];

function doGet(e) {
  const p = (e && e.parameter) || {};
  const t = HtmlService.createTemplateFromFile('Index');
  const k = p.k ? String(p.k) : '';
  t.awkey = k.replace(/[^A-Za-z0-9_-]/g, '').slice(0, 40);
  return t.evaluate()
    .setTitle('Cybersecurity Awareness · Demo')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

/** يقرأ الأوراق: d = النص كما يظهر، r = القيمة (رقم أو تاريخ yyyy-MM-dd) */
function awGetData(k) {
  const ss = ss_();
  const tz = ss.getSpreadsheetTimeZone();
  const role = awRole_(k);
  if (role === 'locked') return { sheets: {}, url: '', ver: awVersion(), role: role };
  const sheets = {};
  AW_SHEETS.forEach(function (name) {
    if (name === AW_SET) return; // المفاتيح ما تنرسل للمتصفح
    const sh = ss.getSheetByName(name);
    if (!sh || sh.getLastRow() === 0) return;
    const rg = sh.getRange(1, 1, sh.getLastRow(), Math.max(sh.getLastColumn(), 1));
    const raw = rg.getValues().map(function (row) {
      return row.map(function (v) {
        if (v instanceof Date) return Utilities.formatDate(v, tz, 'yyyy-MM-dd');
        if (typeof v === 'number') return v;
        return null;
      });
    });
    sheets[name] = { d: rg.getDisplayValues(), r: raw };
  });
  return { sheets: sheets, url: '', ver: awVersion(), role: role };
}

/** نسخة عرض: أي زائر يشوف المنصة (بيانات وهمية). مفتاح المشرف اختياري يفتح وضع المشرف */
function awRole_(k) {
  k = String(k || '').replace(/[^A-Za-z0-9_-]/g, '');
  try {
    const sh = ss_().getSheetByName(AW_SET);
    if (sh && k) {
      const v = sh.getDataRange().getValues();
      for (let i = 0; i < v.length; i++) {
        if (String(v[i][0]).trim() === 'مفتاح المشرف' && k === String(v[i][1] || '').trim()) return 'admin';
      }
    }
  } catch (e) { console.log('awRole_: ' + e); }
  return 'management';
}

/** رقم يتغير مع كل تعديل في الشيت، عشان المنصة تتحدّث تلقائياً */
function awVersion() {
  return PropertiesService.getScriptProperties().getProperty('aw_ver') || '0';
}

function onEdit(e) {
  PropertiesService.getScriptProperties().setProperty('aw_ver', String(Date.now()));
}
