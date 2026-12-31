/**
 * منصة برنامج التوعية بالأمن السيبراني · النسخة الكاملة
 * Cybersecurity Awareness Program Platform · full version
 *
 * تقرأ الخطة من أوراق هذا الملف (القالب العربي أو الإنجليزي) وتعرضها في المنصة، وتتولى:
 *  - طلب النشر الشهري لفريق التواصل الداخلي بالمحتوى الجاهز من عمود «المحتوى الجاهز»
 *  - طلب تجهيز الورش لقسم التدريب مع محاورها
 *  - زر «تم النشر» في الإيميل يحدّث حالة النشاط إلى «مكتمل»
 *  - إنشاء استبيان قياس الوعي في Google Forms من ورقة «استبيان الوعي»
 * التشغيل: افتح الشيت، ثم قائمة «منصة التوعية» ← «تجهيز التنبيهات (مرة واحدة)»، وعبّئ ورقة «إعدادات التنبيهات».
 */

const AW_PLAN = 'الخطة السنوية';
const AW_WS_SHEET = 'محاور الورش';
const AW_SURVEY = 'استبيان الوعي';
const AW_SHEETS = [
  'نظرة عامة', 'الخطة السنوية', 'أرشيف السنة السابقة', 'المواءمة مع ECC', 'مكتبة المحتوى', 'محاور الورش', 'المؤشرات', 'استبيان الوعي',
  'إعدادات التنبيهات', 'سجل طلبات التصميم'
];
const AW_PRIVATE = ['إيميل التواصل الداخلي', 'نسخة (CC)', 'إيميل قسم التدريب', 'نسخة التدريب (CC)', 'إيميلات المشرفين', 'إيميلات العرض', 'مفتاح المشرف', 'مفتاح العرض'];

/* النسخة الإنجليزية من القالب: أسماء أوراقها، وترجمة نصوصها إلى العربية قبل إرسالها للمنصة.
   English template: its sheet names, and a map that turns its text into Arabic for the platform,
   which then shows it in Arabic or English. */
const AW_EN_SHEETS = {"نظرة عامة": "Overview", "لوحة المتابعة": "Tracking Dashboard", "الخطة السنوية": "Annual Plan", "أرشيف السنة السابقة": "Previous Year Archive", "المواءمة مع ECC": "ECC Alignment", "مكتبة المحتوى": "Content Library", "محاور الورش": "Workshop Topics", "المؤشرات": "Indicators", "استبيان الوعي": "Awareness Survey"};
const AW_EN = {"Ready content": "المحتوى الجاهز", "IoT device security in the workplace": "أمن أجهزة إنترنت الأشياء في بيئة العمل", "Why system and application updates matter": "أهمية تحديثات الأنظمة والتطبيقات", "Managing passwords securely": "إدارة كلمات المرور بأمان", "Security awareness survey – start of year": "استبيان قياس الوعي الأمني – بداية العام", "Security awareness survey – end of year": "استبيان قياس الوعي الأمني – نهاية العام", "Program and plan approval by the authorizing official": "اعتماد برنامج وخطة التوعية من صاحب الصلاحية", "Security settings for mobile devices": "الإعدادات الأمنية للأجهزة المحمولة", "Annual acknowledgment of cybersecurity policies": "الإقرار السنوي بسياسات الأمن السيبراني", "Fake invoice fraud": "الاحتيال عبر الفواتير المزيّفة", "Phone call fraud (vishing)": "الاحتيال عبر المكالمات الهاتفية", "Messaging app fraud": "الاحتيال عبر تطبيقات المراسلة", "National Day offer scams": "الاحتيال عبر عروض اليوم الوطني", "Responsible use of generative AI": "الاستخدام المسؤول للذكاء الاصطناعي التوليدي", "Acceptable use of work devices": "الاستخدام المقبول لأجهزة العمل", "Insider threats": "التهديدات الداخلية", "Cybersecurity onboarding awareness for new employees": "التوعية بالأمن السيبراني للموظفين الجدد عند المباشرة", "Privacy on social media": "الخصوصية في وسائل التواصل الاجتماعي", "Lessons learned this year": "الدروس المستفادة خلال العام", "Documents left on printers": "المستندات المتروكة على الطابعات", "IT support impersonation": "انتحال صفة الدعم الفني", "Ransomware: prevention and response": "برامج الفدية: الوقاية والاستجابة", "Securing your home network": "تأمين الشبكة المنزلية", "Information classification and protection": "تصنيف المعلومات وحمايتها", "Protecting customer data": "حماية بيانات العملاء", "First phishing simulation campaign": "حملة محاكاة التصيّد الأولى", "Second phishing simulation campaign": "حملة محاكاة التصيّد الثانية", "Specialized training plan for the cybersecurity team": "خطة التدريب التخصصي لفريق الأمن السيبراني", "Five signs of a fraudulent message": "خمس علامات للرسائل الاحتيالية", "Case study: stages of a breach": "دراسة حالة: مراحل حادثة اختراق", "E-learning: cybersecurity fundamentals": "دورة إلكترونية: أساسيات الأمن السيبراني", "E-learning: handling sensitive data": "دورة إلكترونية: التعامل مع البيانات الحساسة", "Suspicious QR codes": "رموز QR المشبوهة", "The 3-2-1 backup rule": "قاعدة النسخ الاحتياطي 3-2-1", "Lock your screen when you leave your desk": "قفل الشاشة عند مغادرة المكتب", "Awareness program review – Q1": "مراجعة تطبيق برنامج التوعية – الربع الأول", "Awareness program review – Q3": "مراجعة تطبيق برنامج التوعية – الربع الثالث", "Awareness program review – Q2": "مراجعة تطبيق برنامج التوعية – الربع الثاني", "Awareness program review – Q4": "مراجعة تطبيق برنامج التوعية – الربع الرابع", "Cybersecurity Awareness Month competitions": "مسابقات شهر التوعية بالأمن السيبراني", "Mid-year cybersecurity competition": "مسابقة منتصف العام في الأمن السيبراني", "Competition: spot the fake links": "مسابقة: التعرّف على الروابط المزيّفة", "Sharing files through cloud services": "مشاركة الملفات عبر الخدمات السحابية", "Software & application developers workshop: secure coding": "ورشة العاملين في تطوير البرامج والتطبيقات: البرمجة الآمنة", "HR workshop: cybersecurity across the employee lifecycle": "ورشة الموارد البشرية: الأمن السيبراني في دورة حياة الموظف", "Supervisory & executive roles workshop: cyber risk": "ورشة الوظائف الإشرافية والتنفيذية: المخاطر السيبرانية", "IT asset operators workshop: incident response": "ورشة مشغّلي الأصول المعلوماتية والتقنية: الاستجابة للحوادث", "Screen infographic": "إنفوجرافيك الشاشات", "Survey": "استبيان", "Short podcast": "بودكاست قصير", "E-learning": "تدريب إلكتروني", "Phishing campaign": "حملة تصيّد", "Text message (SMS)": "رسالة نصية (SMS)", "Short video": "فيديو قصير", "Interactive simulation": "محاكاة تفاعلية", "Periodic review": "مراجعة دورية", "Competition": "مسابقة", "Printed poster": "ملصق مطبوع", "Intranet post": "منشور الشبكة الداخلية", "Email newsletter": "نشرة بريدية", "Workshop": "ورشة عمل", "Senior management": "الإدارة العليا", "Software & application developers": "العاملون في تطوير البرامج والتطبيقات", "Finance & procurement": "المالية والمشتريات", "Human Resources": "الموارد البشرية", "New employees": "الموظفون الجدد", "Supervisory & executive roles": "الوظائف الإشرافية والتنفيذية", "All employees": "جميع الموظفين", "Cybersecurity team": "فريق الأمن السيبراني", "IT asset operators": "مشغّلو الأصول المعلوماتية والتقنية", "Cybersecurity": "الأمن السيبراني", "Internal Communications": "التواصل الداخلي", "Completion ≥ 90%": "إكمال ≥ 90%", "Response ≥ 65%": "استجابة ≥ 65%", "Listens ≥ 30%": "استماع ≥ 30%", "Posted on every floor": "تعليق في كل الطوابق", "Approved review report": "تقرير مراجعة معتمد", "Attendance ≥ 85%": "حضور ≥ 85%", "Shown for 10 days": "عرض 10 أيام", "Reads ≥ 50%": "قراءات ≥ 50%", "Participation ≥ 40%": "مشاركة ≥ 40%", "Participation ≥ 70%": "مشاركة ≥ 70%", "Views ≥ 50%": "مشاهدات ≥ 50%", "Open rate ≥ 60%": "معدل فتح ≥ 60%", "Clicks < 8% · reports ≥ 40%": "نقر < 8% · تبليغ ≥ 40%", "Delivery ≥ 95%": "وصول ≥ 95%", "Key attacks targeting similar organizations": "أبرز الهجمات التي تستهدف الجهات المماثلة", "During employment: acknowledging cybersecurity policies": "أثناء العمل: الإقرار بسياسات الأمن السيبراني", "During employment: awareness at onboarding and throughout": "أثناء العمل: التوعية عند المباشرة وخلال العمل", "How senior officials are targeted with tailored messages": "أساليب استهداف كبار المسؤولين برسائل مخصّصة", "Most common web application vulnerabilities and how to avoid them": "أكثر الثغرات شيوعًا في تطبيقات الويب وطرق تفاديها", "API security": "أمن واجهات API", "Security screening for cybersecurity and privileged roles (1-9-3-2)": "إجراء المسح الأمني لوظائف الأمن السيبراني والوظائف ذات الصلاحيات الحساسة (⁦1-9-3-2⁩)", "Secrets management in code": "إدارة الأسرار في الشيفرة البرمجية", "Disabling unnecessary services and default settings": "إغلاق الخدمات غير الضرورية والإعدادات الافتراضية", "Revoking access and returning assets as soon as employment ends (1-9-5)": "إلغاء صلاحيات الدخول وإعادة أصول الجهة فور انتهاء العلاقة الوظيفية (⁦1-9-5⁩)", "Employees review the policies and sign the acknowledgment form (1-9-4-2)": "اطلاع العاملين على السياسات وتوقيعهم على نموذج الإقرار (⁦1-9-4-2⁩)", "Detecting suspicious activity early": "اكتشاف النشاط المشبوه مبكرًا", "The financial impact of incidents": "الأثر المالي للحوادث", "Roles and steps from detection to recovery": "الأدوار والخطوات من الاكتشاف إلى التعافي", "Authentication and authorization": "التحقق من الهوية وتحديد الصلاحيات", "Verifying restorability, not just taking backups": "التحقق من قابلية الاستعادة وعدم الاكتفاء بأخذ النسخ", "Obligations for collecting and storing employee data under the Personal Data Protection Law": "التزامات الجهة في جمع بيانات الموظفين وحفظها وفق نظام حماية البيانات الشخصية", "Whaling: phishing aimed at executives": "التصيّد الموجّه للتنفيذيين", "Expected incident costs and the value of investing in prevention": "التكلفة المتوقعة للحوادث وجدوى الاستثمار في الوقاية", "Secure code review": "المراجعة الأمنية للشيفرة البرمجية", "Backup and recovery": "النسخ الاحتياطي والاستعادة", "Avoiding hard-coded passwords and keys": "تجنّب تضمين كلمات المرور والمفاتيح في الشيفرة البرمجية", "System hardening": "تحصين الأنظمة", "Including cybersecurity responsibilities and confidentiality clauses in contracts (1-9-3-1)": "تضمين مسؤوليات الأمن السيبراني وبنود السرية في العقود (⁦1-9-3-1⁩)", "Providing awareness before granting access and throughout employment (1-9-4-1)": "تقديم التوعية قبل منح صلاحيات الدخول وخلال العلاقة المهنية (⁦1-9-4-1⁩)", "Protecting employee data": "حماية بيانات الموظفين", "Incident response plan": "خطة الاستجابة للحوادث", "Security review steps before merging code": "خطوات المراجعة الأمنية قبل دمج الشيفرة", "Leadership’s role in governance": "دور القيادة في الحوكمة", "At exit: revoking access and returning assets": "عند الانتهاء: إلغاء الصلاحيات وإعادة الأصول", "Before hiring: screening for sensitive roles": "قبل التوظيف: المسح الأمني للوظائف الحساسة", "Before hiring: confidentiality clauses in contracts": "قبل التوظيف: بنود السرية في عقود العاملين", "Log monitoring": "مراقبة السجلات", "Leadership’s responsibility for approving and following up on policies": "مسؤولية القيادة في اعتماد السياسات ومتابعتها", "The current threat landscape": "مشهد التهديدات الحالي", "2026 awareness program and plan approval": "اعتماد برنامج وخطة التوعية 2026", "Awareness survey – start of year": "استبيان قياس الوعي – بداية العام", "Password and two-factor authentication basics": "أساسيات كلمات المرور والمصادقة الثنائية", "Recognizing phishing emails": "التعرّف على رسائل التصيّد", "Security when working remotely": "الأمن في العمل عن بُعد", "AI at work": "الذكاء الاصطناعي في العمل", "Financial fraud by email": "الاحتيال المالي عبر البريد", "Lock your device when you leave": "قفل الجهاز عند المغادرة", "Public Wi-Fi networks": "شبكات Wi-Fi العامة", "Information classification": "تصنيف المعلومات", "How to report a security incident": "كيف تبلّغ عن حادثة أمنية", "Social engineering at work": "الهندسة الاجتماعية في مكان العمل", "Real breach stories": "قصص اختراق حقيقية", "Acceptable use policy": "سياسة الاستخدام المقبول", "Social media security": "أمن وسائل التواصل الاجتماعي", "Sales season scam alert": "تنبيه احتيال موسم العروض", "Clean desk, clear screen": "مكتب نظيف وشاشة نظيفة", "Cybersecurity fundamentals for employees": "أساسيات الأمن السيبراني للموظفين", "New employee onboarding awareness": "توعية الموظفين الجدد عند المباشرة", "Cybersecurity Awareness Month competition": "مسابقة شهر التوعية بالأمن السيبراني", "Simulation: fraudulent messages": "محاكاة: الرسائل الاحتيالية", "Annual phishing simulation campaign": "حملة محاكاة التصيّد السنوية", "Supervisory & executive roles workshop": "ورشة الوظائف الإشرافية والتنفيذية", "Incident response workshop": "ورشة الاستجابة للحوادث", "Program review – Q1": "مراجعة البرنامج – الربع الأول", "Program review – Q2": "مراجعة البرنامج – الربع الثاني", "Program review – Q3": "مراجعة البرنامج – الربع الثالث", "Program review – Q4": "مراجعة البرنامج – الربع الرابع", "Awareness survey – end of year": "استبيان قياس الوعي – نهاية العام", "Ongoing": "مستمر", "To be scheduled": "يُحدَّد لاحقًا", "Delivered as planned; target met": "نُفّذ وفق الخطة وتحقق المؤشر المستهدف", "Content being prepared and coordinated for publishing": "جارٍ إعداد المحتوى والتنسيق للنشر", "Ongoing throughout the year": "نشاط مستمر طوال العام", "Behind schedule; follow-up needed with the owner": "متأخر عن الموعد المخطط ويتطلب متابعة مع الجهة المسؤولة", "Scheduled in the plan": "مجدول ضمن الخطة", "Postponed to the next quarter due to operational priorities": "أُجّل إلى الربع التالي لتعارضه مع أولويات تشغيلية", "Cancelled; its content was merged into another plan activity": "أُلغي النشاط ودُمج محتواه في نشاط آخر ضمن الخطة", "Run confidentially; results are reported in the indicators report": "نُفّذت الحملة بسرية، وتُعرض نتائجها في تقرير المؤشرات", "During campaign": "ضمن فترة الحملة", "Ongoing all year": "مستمر طوال العام", "Confidential · no prior notice": "سري · دون إشعار مسبق", "* Illustrative figures for the demo version; they do not represent a real organization. They match the “Impact” page in the platform.": "* أرقام توضيحية لنسخة العرض، ولا تمثّل بيانات جهة حقيقية. وهي نفسها المعروضة في صفحة «الأثر» بالمنصة.", "* Same data shown in the platform’s 2026 archive.": "* البيانات نفسها المعروضة في أرشيف 2026 بالمنصة.", "1-9-3, 1-9-4, 1-9-5": "1-9-3، 1-9-4، 1-9-5", "10 hours": "10 ساعات", "15 min": "15 دقيقة", "20 min": "20 دقيقة", "45–60 min": "45–60 دقيقة", "150–250 words": "150–250 كلمة", "5 questions": "5 أسئلة", "5–7 min": "5–7 دقائق", "60–90 sec": "60–90 ثانية", "ECC: controls 1-9 and 1-10": "ECC: الضابطان 1-9 و1-10", "Nova Tech (fictional organization)": "Nova Tech (جهة وهمية)", "Nova Tech (fictional organization) · portfolio demo · all data is fictional · status as of 1 October 2027": "Nova Tech (جهة وهمية) · نسخة عرض ضمن ملف الأعمال · جميع البيانات وهمية · الحالة كما في 1 أكتوبر 2027", "[Organization name]": "[اسم الجهة]", "[Organization name] · blank template ready to fill": "[اسم الجهة] · قالب فارغ جاهز للتعبئة", "[Name]": "[الاسم]", "[Classification]": "[التصنيف]", "[Document number]": "[رقم الوثيقة]", "January": "يناير", "February": "فبراير", "March": "مارس", "April": "أبريل", "May": "مايو", "June": "يونيو", "July": "يوليو", "August": "أغسطس", "September": "سبتمبر", "October": "أكتوبر", "November": "نوفمبر", "December": "ديسمبر", "2026 Archive": "أرشيف 2026", "Previous Year Archive": "أرشيف السنة السابقة", "Awareness survey questions for the start and end of the year.": "أسئلة استبيان قياس الوعي في بداية العام ونهايته.", "I can protect work data from intrusion attempts.": "أستطيع حماية بيانات العمل من محاولات الاختراق.", "Best used for": "أفضل استخدام", "Quarter colors in the annual plan": "ألوان الأرباع في الخطة السنوية", "Interactive activities": "أنشطة تفاعلية", "The fully delivered 2026 plan (31 activities) that the program was developed from.": "أنشطة خطة 2026 المنفّذة بالكامل (31 نشاطًا) التي طُوّر البرنامج بناءً عليها.", "Delivered activities from the previous year’s plan, for comparison and building on.": "أنشطة خطة السنة السابقة المنفّذة، للمقارنة والبناء عليها.", "Awareness types": "أنواع التوعية", "Proof of awareness content on safe use of mobile devices and storage media.": "إثبات تقديم محتوى توعوي للتعامل الآمن مع الأجهزة المحمولة ووسائط التخزين.", "Proof of awareness content on safe use of email and phishing messages.": "إثبات تقديم محتوى توعوي للتعامل الآمن مع البريد الإلكتروني ورسائل التصيّد.", "Proof of awareness content on safe internet browsing.": "إثبات تقديم محتوى توعوي للتعامل الآمن مع خدمات تصفح الإنترنت.", "Proof of awareness content on safe use of social media.": "إثبات تقديم محتوى توعوي للتعامل الآمن مع وسائل التواصل الاجتماعي.", "Total activities": "إجمالي الأنشطة", "Total activities delivered in 2026:": "إجمالي الأنشطة المنفّذة في 2026:", "Guidance available all year": "إرشادات متاحة طوال العام", "Prepared by": "إعداد", "Alert Settings": "إعدادات التنبيهات", "Settings linking the file to the tracking platform (Google Apps Script).": "إعدادات ربط الملف بمنصة المتابعة (Google Apps Script).", "Mandatory training completion": "إكمال التدريب الإلزامي", "Internal Communications email": "إيميل التواصل الداخلي", "Awareness Survey": "استبيان الوعي", "Approved by": "اعتماد", "Lower is better": "الأقل أفضل", "Linked activities": "الأنشطة المرتبطة", "Activities delivered on time": "الأنشطة المنفّذة في موعدها", "Version": "الإصدار", "Setting": "الإعداد", "Compliance": "الامتثال", "Date": "التاريخ", "Urgent alerts and seasonal scams": "التحذيرات العاجلة وحالات الاحتيال الموسمية", "Training for software and application developers and IT asset operators.": "التدريب للعاملين في تطوير البرامج والتطبيقات والمشغلين للأصول المعلوماتية والتقنية.", "Training for supervisory and executive roles, including whale phishing.": "التدريب للوظائف الإشرافية والتنفيذية، بما في ذلك التصيّد الموجّه للتنفيذيين (Whale Phishing).", "Classification": "التصنيف", "Safe handling of mobile devices and storage media.": "التعامل الآمن مع الأجهزة المحمولة ووسائط التخزين.", "Safe handling of email services, especially phishing and social engineering messages.": "التعامل الآمن مع خدمات البريد الإلكتروني، خصوصًا مع رسائل التصيّد الإلكتروني والهندسة الاجتماعية.", "Safe handling of internet browsing, especially suspicious websites and links.": "التعامل الآمن مع خدمات تصفح الإنترنت، خصوصًا المواقع والروابط المشبوهة.", "Safe handling of social media.": "التعامل الآمن مع وسائل التواصل الاجتماعي.", "Engagement": "التفاعل", "Delivery": "التنفيذ", "Signature": "التوقيع", "Organization": "الجهة", "Status": "الحالة", "Annual Plan": "الخطة السنوية", "Options": "الخيارات", "Quarter": "الربع", "Q1": "الربع الأول", "Q2": "الربع الثاني", "Q3": "الربع الثالث", "Q4": "الربع الرابع", "Fraudulent messages / Ransomware / Mobile devices / Artificial intelligence / Social media / Other": "الرسائل الاحتيالية / برامج الفدية / الأجهزة المحمولة / الذكاء الاصطناعي / وسائل التواصل الاجتماعي / أخرى", "Question": "السؤال", "Behavior": "السلوك", "Month": "الشهر", "Length / size": "الطول / الحجم", "Title": "العنوان", "Category": "الفئة", "Target audience": "الفئة المستهدفة", "Channel": "القناة", "Value": "القيمة", "Efficiency": "الكفاءة", "Indicator": "المؤشر", "Expected indicator": "المؤشر المتوقع", "Indicators": "المؤشرات", "Mandatory basics for all employees": "المتطلبات الأساسية الإلزامية لجميع الموظفين", "Pillar": "المحور", "Expected outputs (evidence)": "المخرجات المتوقعة (الأدلة)", "Duration": "المدة", "Reference": "المرجع", "Reference: Guide to Essential Cybersecurity Controls Implementation – National Cybersecurity Authority (NCA)": "المرجع: الدليل الإرشادي لتطبيق الضوابط الأساسية للأمن السيبراني – الهيئة الوطنية للأمن السيبراني", "Owner": "المسؤول", "Target": "المستهدف", "Competition participation": "المشاركة في المسابقات", "Knowledge": "المعرفة", "ECC Alignment": "المواءمة مع ECC", "Topics that need detailed explanation": "المواضيع التي تتطلب شرحًا مفصّلًا", "Activity": "النشاط", "Purpose": "الهدف", "Topic objective": "الهدف من المحور", "Reach": "الوصول", "50% reduction": "انخفاض 50%", "Near printers, elevators and break areas": "بالقرب من الطابعات والمصاعد وأماكن الاستراحة", "Start and end of the year": "بداية العام ونهايته", "Training programs for supervisory and executive roles, with certificates.": "برامج التدريب المخصصة للوظائف الإشرافية والتنفيذية، وشهادات تدريبية.", "Approved training programs for developers and operators, with certificates.": "برامج التدريب المعتمدة للمطورين والمشغلين، وشهادات تدريبية.", "Cybersecurity Awareness Program 2027": "برنامج التوعية بالأمن السيبراني 2027", "Cybersecurity Awareness Program [Year]": "برنامج التوعية بالأمن السيبراني [السنة]", "An annual program approved by the authorizing official, delivered through 13 channels in coordination with HR and Internal Communications.": "برنامج سنوي معتمد من صاحب الصلاحية ينفَّذ عبر 13 قناة، بالتنسيق مع الموارد البشرية والتواصل الداخلي.", "Email, screens, video, podcast, intranet, SMS, poster, e-learning, competition, simulation, survey": "بريد، شاشات، فيديو، بودكاست، الشبكة الداخلية، رسالة نصية، ملصق، تدريب إلكتروني، مسابقة، محاكاة، استبيان", "After follow-up automation · lower is better": "بعد أتمتة المتابعة · الأقل أفضل", "Document details": "بيانات الوثيقة", "Prepared on": "تاريخ الإعداد", "Completion date": "تاريخ الإنجاز", "+15-point improvement": "تحسّن +15 نقطة", "Hands-on practice with a scam scenario": "تدريب عملي على موقف احتيال", "Training & workshops": "تدريب وورش", "A constant reminder in the workplace": "تذكير دائم في مكان العمل", "Implement the approved awareness program, including assessing all employees’ security awareness and addressing weaknesses.": "تطبيق البرنامج المعتمد للتوعية، بما في ذلك تقييم الوعي الأمني لجميع العاملين وتحديد نقاط الضعف ومعالجتها.", "Develop and approve a periodic multi-channel awareness program to raise awareness and build a positive cybersecurity culture.": "تطوير واعتماد برنامج للتوعية عبر قنوات متعددة دوريًا لتعزيز الوعي وبناء ثقافة إيجابية للأمن السيبراني.", "Changing a specific behavior": "تعديل سلوك محدّد", "Self-paced learning with a quiz and certificate": "تعلّم ذاتي يتضمن اختبارًا وشهادة", "Cybersecurity requirements during employment: awareness at onboarding and throughout, and policy acknowledgment.": "تغطية متطلبات الأمن السيبراني خلال العلاقة المهنية: التوعية عند بداية المهنة وخلالها، والإقرار بالسياسات.", "Cybersecurity requirements before employment: confidentiality clauses in contracts and screening for sensitive roles.": "تغطية متطلبات الأمن السيبراني قبل بدء العلاقة المهنية: بنود السرية في العقود، والمسح الأمني للوظائف الحساسة.", "Engagement and friendly competition": "تفاعل وتنافس بين الموظفين", "Enable sending": "تفعيل الإرسال", "Report": "تقرير", "A quick alert that reaches all employees": "تنبيه سريع يصل إلى جميع الموظفين", "New employee onboarding awareness, the annual policy acknowledgment and the HR workshop.": "توعية الموظفين الجدد عند المباشرة، والإقرار السنوي بالسياسات، وورشة الموارد البشرية.", "Provide specialized training for cybersecurity department staff.": "توفير التدريب التخصصي لموظفي الإدارة المعنية بالأمن السيبراني.", "All channels go to Internal Communications except workshops (sent to Training) and phishing campaigns (confidential)": "تُرسل جميع القنوات إلى فريق التواصل باستثناء الورش (تُرسل إلى قسم التدريب) وحملات التصيّد (سرية)", "New": "جديد", "All of the year’s activities by quarter and month, with channel, audience, owner, indicator and control number.": "جميع أنشطة العام مرتبة حسب الربع والشهر، مع القناة والفئة والمسؤول والمؤشر ورقم الضابط.", "The program action plan, published awareness content and participant lists.": "خطة العمل لتطبيق البرنامج، والبرامج التوعوية المنشورة، وقوائم المستفيدين.", "A specialized training plan for the cybersecurity team, coordinated with the Training department.": "خطة تدريب تخصصي لفريق الأمن السيبراني بالتنسيق مع الإدارة المعنية بالتدريب.", "An annual plan with dates, owners and indicators, plus an awareness survey at the start and end of the year.": "خطة سنوية بتواريخ ومسؤولين ومؤشرات، مع استبيان قياس الوعي في بداية العام ونهايته.", "Approved training plans and programs, with cybersecurity certificates.": "خطط وبرامج التدريب المعتمدة، وشهادات تدريبية في مجال الأمن السيبراني.", "Always / Often / Sometimes / Rarely": "دائمًا / غالبًا / أحيانًا / نادرًا", "Reference link": "رابط المرجع", "Maps each control in 1-9 and 1-10 to the activities that meet it and the required evidence.": "ربط كل ضابط من الضابطين 1-9 و1-10 بالأنشطة التي تحققه والأدلة المطلوبة.", "One message": "رسالة واحدة", "One clear message understood at a glance": "رسالة واحدة واضحة تُفهم بنظرة", "Raseel Almutairi": "رسيل المطيري", "Control no.": "رقم الضابط", "Document no.": "رقم الوثيقة", "Monthly plan follow-up hours": "ساعات متابعة الخطة شهريًا", "2 hours": "ساعتان", "Confidential": "سري", "Two lines": "سطران", "Notes": "ملاحظات", "Explaining one topic with practical steps": "شرح موضوع واحد بخطوات عملية", "Awareness Month and mid-year": "شهر التوعية ومنتصف العام", "Interactive page": "صفحة تفاعلية", "One image": "صورة واحدة", "ECC control": "ضابط ECC", "ECC controls covered": "ضوابط ECC مغطّاة", "Sending method": "طريقة الإرسال", "Public – demo": "عام – عرض تجريبي", "A memorable real-life scenario": "عرض موقف واقعي يرسخ في الذاكرة", "When you receive a suspicious email, do you know who to report it to?": "عند استلام رسالة مشبوهة، هل تعرف الجهة المختصة بالإبلاغ؟", "Short video / Infographic / Email newsletter / Competition / Workshop": "فيديو قصير / إنفوجرافيك / نشرة بريدية / مسابقة / ورشة", "Real stories and experiences": "قصص وتجارب واقعية", "Awareness channels": "قنوات التوعية", "The 13 awareness channels: purpose, best use, size, indicator and owner.": "قنوات التوعية الثلاث عشرة: الهدف، وأفضل استخدام، والحجم، والمؤشر، والمسؤول.", "Measurement & follow-up channels": "قنوات القياس والمتابعة", "Interactive & learning channels": "قنوات تفاعلية وتعليمية", "In-office channels": "قنوات داخل المكتب", "Digital channels": "قنوات رقمية", "Measuring actual behavior (confidential)": "قياس السلوك الفعلي (سري)", "Start-of-year vs end-of-year measurement": "قياس بداية العام مقابل نهايته", "Measuring awareness before and after the program": "قياس مستوى الوعي قبل البرنامج وبعده", "Measurement & review": "قياس ومراجعة", "In progress": "قيد التنفيذ", "How the program meets it": "كيف يحققه البرنامج", "No": "لا", "#": "م", "Postponed": "مؤجل", "Program impact indicators: 2026 results compared with 2027.": "مؤشرات أثر البرنامج: نتائج 2026 مقارنة بنتائج 2027.", "Program impact indicators: previous year compared with the current year.": "مؤشرات أثر البرنامج: نتائج السنة السابقة مقارنة بالسنة الحالية.", "Program indicators": "مؤشرات البرنامج", "Which topic would you like future awareness to cover?": "ما الموضوع الذي ترغب في التوعية به مستقبلًا؟", "How often do you read the security newsletters you receive?": "ما مدى اطلاعك على النشرات الأمنية التي تصلك؟", "Which type of awareness content is most useful to you?": "ما نوع المحتوى التوعوي الأكثر فائدة لك؟", "Tracking and documenting program delivery": "متابعة تطبيق البرنامج وتوثيقه", "Control requirement": "متطلب الضابط", "Average awareness survey score": "متوسط نتيجة استبيان الوعي", "Workshop Topics": "محاور الورش", "Topics of each specialized workshop and the objective of each.": "محاور كل ورشة متخصصة والهدف من كل محور.", "Awareness content delivered before access is granted, and a signed cybersecurity policy acknowledgment form.": "محتوى توعوي مقدَّم قبل منح صلاحيات الدخول، ونموذج إقرار موقّع بسياسات الأمن السيبراني.", "Audio content to listen to on the go": "محتوى صوتي يُستمع إليه أثناء التنقل", "Content on mobile device settings, updates, IoT devices and acceptable use.": "محتوى عن إعدادات الأجهزة المحمولة والتحديثات وأجهزة إنترنت الأشياء والاستخدام المقبول.", "Content on social media privacy, messaging app fraud and seasonal offer scams.": "محتوى عن الخصوصية في وسائل التواصل والاحتيال عبر تطبيقات المراسلة والعروض الموسمية.", "Content on fraudulent messages, calls, impersonation and fake invoices, plus two phishing simulation campaigns.": "محتوى عن الرسائل الاحتيالية والمكالمات وانتحال الصفة والفواتير المزيّفة، وحملتا محاكاة للتصيّد.", "Content on fake links, QR codes, cloud services, AI tools and home networks.": "محتوى عن الروابط المزيّفة ورموز QR والخدمات السحابية وأدوات الذكاء الاصطناعي والشبكة المنزلية.", "Specialized content for each department": "محتوى متخصص لكل إدارة", "File contents": "محتويات الملف", "The exit topic in the HR workshop: revoking access and returning assets.": "محور إنهاء الخدمة في ورشة الموارد البشرية: إلغاء الصلاحيات وإعادة الأصول.", "Risks specific to the department’s work": "مخاطر خاصة بطبيعة عمل الإدارة", "Times used in the plan": "مرات الاستخدام في الخطة", "Review the awareness program implementation periodically (e.g., quarterly).": "مراجعة تطبيق برنامج التوعية دوريًا (مثلًا: ربع سنوي).", "A review at the end of each quarter and a lessons-learned report at year end.": "مراجعة في نهاية كل ربع، وتقرير الدروس المستفادة في نهاية العام.", "Review and revoke employee access immediately when employment ends.": "مراجعة وإلغاء صلاحيات العاملين مباشرة بعد انتهاء العلاقة الوظيفية.", "Twice a year without prior notice": "مرتان سنويًا دون إشعار مسبق", "A lasting reference employees can return to": "مرجع دائم يعود إليه الموظف", "Attached · demo": "مرفق · نسخة عرض", "Draft": "مسودة", "Experiencing the scenario with no risk": "معايشة الموقف دون أي مخاطر", "Email newsletter open rate": "معدل فتح النشرات البريدية", "View key": "مفتاح العرض", "Admin key": "مفتاح المشرف", "Short article": "مقال قصير", "Content Library": "مكتبة المحتوى", "Completed": "مكتمل", "Cancelled": "ملغي", "Of all plan activities": "من إجمالي أنشطة الخطة", "Program alignment with controls 1-9 and 1-10 of the Essential Cybersecurity Controls (ECC)": "مواءمة البرنامج مع الضابطين 1-9 و1-10 من الضوابط الأساسية للأمن السيبراني (ECC)", "Strongly agree / Agree / Neutral / Disagree / Strongly disagree": "موافق بشدة / موافق / محايد / غير موافق / غير موافق بشدة", "Program review results, the compliance assessment table and the compliance assessment report.": "نتائج مراجعة تطبيق البرنامج، وجدول تقييم الالتزام، وتقرير تقييم الالتزام.", "Current year result": "نتيجة السنة الحالية", "Current year result (2027)": "نتيجة السنة الحالية (2027)", "Previous year result": "نتيجة السنة السابقة", "Previous year result (2026)": "نتيجة السنة السابقة (2026)", "December result": "نتيجة ديسمبر", "January result": "نتيجة يناير", "Suspicious email reporting rate": "نسبة التبليغ عن الرسائل المشبوهة", "Phishing simulation click rate": "نسبة النقر في محاكاة التصيّد", "Demo version: sending disabled": "نسخة عرض: الإرسال معطّل", "A short tip on lobby screens": "نصيحة موجزة على شاشات الاستقبال", "Overview": "نظرة عامة", "Yes, and I know how to report it / Not sure / No": "نعم، وأعرف آلية الإبلاغ / لست متأكدًا / لا", "Signed employee contract templates and proof of security screening.": "نماذج عقود العاملين (نسخة موقّعة)، وإثبات إجراء المسح الأمني.", "A signed clearance form and evidence of account deactivation when employment ends.": "نموذج إخلاء طرف موقّع، ودليل تعطيل الحسابات عند انتهاء العلاقة الوظيفية.", "End of each quarter (control 1-10-5)": "نهاية كل ربع (الضابط 1-10-5)", "Awareness type": "نوع التوعية", "The organization’s approved awareness program document.": "وثيقة برنامج التوعية المعتمدة في الجهة.", "Specialized workshops": "ورش متخصصة", "The software developers workshop (secure coding) and the IT asset operators workshop (incident response).": "ورشة العاملين في تطوير البرامج والتطبيقات (البرمجة الآمنة)، وورشة مشغّلي الأصول المعلوماتية والتقنية (الاستجابة للحوادث).", "The HR workshop covers confidentiality clauses and screening in hiring procedures.": "ورشة الموارد البشرية تغطي بنود السرية والمسح الأمني ضمن إجراءات التوظيف.", "The supervisory and executive roles workshop on cyber risk and targeted phishing.": "ورشة الوظائف الإشرافية والتنفيذية حول المخاطر السيبرانية والتصيّد الموجّه.", "Media": "وسائط", "Replace with a secret admin key (?k=key)": "يُستبدل برمز سري خاص بالمشرف (?k=الرمز)", "Add to the view link: ?k=demo": "يُضاف إلى رابط العرض: ?k=demo", "Covered": "مغطّى", "Not covered": "غير مغطّى", "Tracking Dashboard": "لوحة المتابعة", "Awareness Program Tracking Dashboard": "لوحة متابعة برنامج التوعية", "Updates automatically from the Annual Plan sheet · overdue activities turn red in the plan": "تتحدّث تلقائيًا من ورقة «الخطة السنوية» · المتأخر يتلوّن بالأحمر في الخطة", "Tracking date": "تاريخ المتابعة", "Today, automatically. Overdue: date passed and not completed · Upcoming: within 30 days": "اليوم تلقائيًا. المتأخر: فات تاريخه ولم يكتمل · القادم: خلال 30 يومًا", "Fixed demo date (1 October 2027). For real use, enter =TODAY()": "تاريخ ثابت للعرض (1 أكتوبر 2027). للاستخدام الفعلي اكتب فيه =TODAY()", "Completion rate": "نسبة الإنجاز", "Completed activities": "الأنشطة المكتملة", "Overdue activities": "أنشطة متأخرة", "Upcoming in 30 days": "قادمة خلال 30 يومًا", "Activity status": "حالة الأنشطة", "Count": "العدد", "Share": "النسبة", "Distribution": "التوزيع", "Total": "الإجمالي", "Progress by quarter": "الإنجاز حسب الربع", "Activities": "الأنشطة", "Overdue": "المتأخر", "Progress by awareness channel": "الإنجاز حسب قناة التوعية", "ECC control coverage": "تغطية ضوابط ECC", "Controls covered": "الضوابط المغطّاة", "Details in the ECC Alignment sheet": "التفاصيل في ورقة «المواءمة مع ECC»", "Completion rate, overdue and upcoming activities, progress by quarter and channel, and ECC coverage, all automatic.": "نسبة الإنجاز، والمتأخر، والقادم، والإنجاز حسب الربع والقناة، وتغطية ECC، كلها تلقائيًا."};
function awAr_(v) {
  const k = String(v).trim();
  return Object.prototype.hasOwnProperty.call(AW_EN, k) ? AW_EN[k] : v;
}

/** ورقة باسمها العربي، أو باسمها في القالب الإنجليزي. en = true إذا كانت إنجليزية */
function awSheet_(name) {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName(name);
  if (sh) return { sh: sh, en: false };
  if (AW_EN_SHEETS[name]) { sh = ss.getSheetByName(AW_EN_SHEETS[name]); if (sh) return { sh: sh, en: true }; }
  return { sh: null, en: false };
}

/** يمنع أي زائر للمنصة من تشغيل دوال الإيميل والإعدادات: تشتغل لصاحبة الحساب فقط */
function awOwnerOnly_() {
  const me = (Session.getEffectiveUser().getEmail() || '').toLowerCase();
  const user = (Session.getActiveUser().getEmail() || '').toLowerCase();
  if (!user || user !== me) throw new Error('غير مصرّح');
}

function doGet(e) {
  const p = (e && e.parameter) || {};
  // رابط التأكيد من الإيميل: ?done=TOKEN → يحدّث حالة النشاط لـ«مكتمل» ويرجّع صفحة شكر
  if (p.done) return awHandleDone_(String(p.done));
  const t = HtmlService.createTemplateFromFile('Index');
  const k = p.k ? String(p.k) : '';
  t.awkey = k.replace(/[^A-Za-z0-9_-]/g, '').slice(0, 40);
  return t.evaluate()
    .setTitle('Cybersecurity Awareness · Command Center')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

/* =====================================================================
 *  تأكيد التجهيز بضغطة من الإيميل (بدون حسابات)
 *  الإيميل يحوي زرّاً برابط ?done=TOKEN. التوكن بصمة ثابتة للنشاط.
 *  الضغط يحوّل الحالة لـ«مكتمل» + تاريخ الإنجاز = اليوم، ويحدّث المنصة فوراً.
 * ===================================================================== */

function awSecret_() {
  const sp = PropertiesService.getScriptProperties();
  let s = sp.getProperty('aw_secret');
  if (!s) { s = Utilities.getUuid().replace(/-/g, '') + Utilities.getUuid().replace(/-/g, ''); sp.setProperty('aw_secret', s); }
  return s;
}

/** توكن قصير آمن مشتق من مفتاح النشاط (sheet|title|iso) */
function awToken_(key) {
  const sig = Utilities.computeHmacSha256Signature(String(key), awSecret_());
  return Utilities.base64EncodeWebSafe(sig).replace(/[^A-Za-z0-9]/g, '').slice(0, 20);
}

/** رابط المنصة المنشور */
function awUrl_() { try { return ScriptApp.getService().getUrl() || ''; } catch (e) { return ''; } }

/** زر «تم التجهيز» للإيميل (ما يظهر في المعاينة) */
function awDoneBtn_(p, test, label) {
  const url = awUrl_();
  if (test || !url) return '';
  const href = url + '?done=' + awToken_(p.key);
  return '<p style="margin:20px 0"><a href="' + href + '" style="background:#16a34a;color:#fff;padding:12px 24px;border-radius:8px;text-decoration:none;font-weight:bold;font-size:14px;display:inline-block">&#10003; ' + awEsc_(label) + '</a></p>' +
    '<p style="font-size:12px;color:#5b7489;margin:0 0 6px">بالضغط على الزر يتحدّث حالة هذا النشاط في منصة التوعية تلقائياً إلى «مكتمل».</p>';
}

/** يبحث عن صف النشاط اللي توكنه = token في الخطة السنوية */
function awFindByToken_(token) {
  const ss = SpreadsheetApp.getActive();
  const tz = ss.getSpreadsheetTimeZone();
  const quarters = [AW_PLAN];
  for (let q = 0; q < quarters.length; q++) {
    const ps = awSheet_(quarters[q]), sh = ps.sh;
    if (!sh || sh.getLastRow() < 2) continue;
    const v = sh.getDataRange().getValues();
    const h = v[0].map(function (x) { return String(ps.en ? awAr_(x) : x).trim(); });
    const cT = h.indexOf('العنوان'), cD = h.indexOf('التاريخ'), cS = h.indexOf('الحالة'), cF = h.indexOf('تاريخ الإنجاز');
    if (cT < 0 || cD < 0) continue;
    for (let i = 1; i < v.length; i++) {
      const title = String(ps.en ? awAr_(v[i][cT]) : v[i][cT]).trim();
      const dt = v[i][cD];
      if (!title || !(dt instanceof Date)) continue;
      const iso = Utilities.formatDate(dt, tz, 'yyyy-MM-dd');
      const key = quarters[q] + '|' + title + '|' + iso;
      if (awToken_(key) === token) {
        return { sh: sh, row: i + 1, statusCol: cS + 1, doneCol: cF + 1, title: title, iso: iso, status: String(cS > -1 ? awAr_(v[i][cS]) : '').trim(), en: ps.en };
      }
    }
  }
  return null;
}

function awHandleDone_(token) {
  token = token.replace(/[^A-Za-z0-9]/g, '').slice(0, 20);
  const hit = awFindByToken_(token);
  let state = 'bad';
  if (hit) {
    if (/منجز|مكتمل|منشور|نُشر|نشر|مغلق/.test(hit.status)) {
      state = 'already';
    } else {
      if (hit.statusCol > 0) {
        try { hit.sh.getRange(hit.row, hit.statusCol).setValue(hit.en ? 'Completed' : 'مكتمل'); }
        catch (e) { try { hit.sh.getRange(hit.row, hit.statusCol).setValue('منشور'); } catch (e2) {} }
      }
      if (hit.doneCol > 0) { try { hit.sh.getRange(hit.row, hit.doneCol).setValue(new Date()); } catch (e) {} }
      awBump_();
      state = 'ok';
    }
  }
  return HtmlService.createHtmlOutput(awConfirmPage_(state, hit))
    .setTitle('تأكيد التجهيز')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1');
}

function awConfirmPage_(state, hit) {
  const title = hit ? awEsc_(hit.title) : '';
  const msg = state === 'ok'
    ? { ic: '✓', c: '#16a34a', h: 'تم التأكيد', p: 'شكراً لك. تم تحديث حالة النشاط «' + title + '» إلى «مكتمل» في منصة التوعية.' }
    : state === 'already'
      ? { ic: '✓', c: '#2563eb', h: 'مسجّل مسبقاً', p: 'النشاط «' + title + '» مُسجَّل بالفعل كمكتمل. شكراً لك.' }
      : { ic: '!', c: '#dc2626', h: 'رابط غير صالح', p: 'تعذّر العثور على النشاط. قد يكون الرابط منتهياً أو غير صحيح.' };
  return '<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8">' +
    '<meta name="viewport" content="width=device-width, initial-scale=1">' +
    '<style>body{margin:0;font-family:Arial,Tahoma,sans-serif;background:#0f1720;color:#e7eef6;display:flex;min-height:100vh;align-items:center;justify-content:center}' +
    '.card{background:#17212e;border:1px solid #243244;border-radius:18px;padding:40px 34px;max-width:420px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.4)}' +
    '.ic{width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:38px;font-weight:bold;color:#fff;margin:0 auto 18px}' +
    'h1{font-size:21px;margin:0 0 10px}p{font-size:15px;line-height:1.8;color:#aebacb;margin:0}</style></head>' +
    '<body><div class="card"><div class="ic" style="background:' + msg.c + '">' + msg.ic + '</div>' +
    '<h1>' + msg.h + '</h1><p>' + msg.p + '</p></div></body></html>';
}


/** يقرأ الأوراق: d = النص كما يظهر، r = القيمة (رقم أو تاريخ yyyy-MM-dd).
 *  القالب الإنجليزي يُترجم للعربية هنا، والمنصة تعرضه بالعربي أو الإنجليزي.
 *  الإيميلات والمفاتيح في ورقة الإعدادات ما تنرسل للمتصفح. */
function awGetData(k) {
  const ss = SpreadsheetApp.getActive();
  const tz = ss.getSpreadsheetTimeZone();
  const role = awRole_(k);
  if (role === 'locked') return { sheets: {}, url: '', ver: awVersion(), role: role };
  const sheets = {};
  AW_SHEETS.forEach(function (name) {
    const ps = awSheet_(name), sh = ps.sh, en = ps.en;
    if (!sh || sh.getLastRow() === 0) return;
    const rg = sh.getRange(1, 1, sh.getLastRow(), Math.max(sh.getLastColumn(), 1));
    const raw = rg.getValues().map(function (row) {
      return row.map(function (v) {
        if (v instanceof Date) return Utilities.formatDate(v, tz, 'yyyy-MM-dd');
        if (typeof v === 'number') return v;
        return null;
      });
    });
    let disp = rg.getDisplayValues();
    if (en) disp = disp.map(function (row, i) {
      return row.map(function (v) {
        if (i === 0 && name === AW_WS_SHEET && String(v).trim() === 'Workshop') return 'الورشة';
        return awAr_(v);
      });
    });
    if (name === AW_SET) disp = disp.map(function (row) {
      if (AW_PRIVATE.indexOf(String(row[0]).trim()) > -1) return [row[0], row[1] ? '✓' : ''].concat(row.slice(2));
      return row;
    });
    sheets[name] = { d: disp, r: raw };
  });
  return { sheets: sheets, url: role === 'admin' ? ss.getUrl() : '', ver: awVersion(), role: role };
}

/** الصلاحية: admin = كل شي، management = عرض تنفيذي فقط، locked = لا صلاحية.
 *  تُحدَّد عبر رمز في الرابط (?k=) أو إيميل المشرف. الآمن افتراضيًا: من لا رمز له ولا هوية = locked. */
function awRole_(k) {
  try {
    k = String(k || '').replace(/[^A-Za-z0-9_-]/g, '');
    const email = (Session.getActiveUser().getEmail() || '').toLowerCase().trim();
    const sh = SpreadsheetApp.getActive().getSheetByName(AW_SET);
    const get = function (label) {
      if (!sh) return '';
      const v = sh.getDataRange().getValues();
      for (let i = 0; i < v.length; i++) if (String(v[i][0]).trim() === label) return String(v[i][1] || '');
      return '';
    };
    const splitE = function (label) { return get(label).toLowerCase().split(/[,،\s]+/).map(function (s) { return s.trim(); }).filter(Boolean); };
    const adminKey = get('مفتاح المشرف').trim();
    const viewKey = get('مفتاح العرض').trim();
    const admins = splitE('إيميلات المشرفين');
    const viewers = splitE('إيميلات العرض');
    // وضع التجربة: لا شيء مُعبّأ → الجميع مشرف
    if (!adminKey && !viewKey && admins.length === 0 && viewers.length === 0) return 'admin';
    // رمز في الرابط (اختياري)
    if (adminKey && k === adminKey) return 'admin';
    if (viewKey && k === viewKey) return 'management';
    // بالإيميل
    if (email && admins.indexOf(email) > -1) return 'admin';
    if (email && viewers.indexOf(email) > -1) return 'management';
    return 'locked';
  } catch (e) { return 'locked'; }
}

/** رقم يتغير مع كل تعديل، عشان المنصة تعرف إن فيه جديد */
function awVersion() {
  return PropertiesService.getScriptProperties().getProperty('aw_ver') || '0';
}

function awBump_() {
  PropertiesService.getScriptProperties().setProperty('aw_ver', String(Date.now()));
}

/** يشتغل تلقائياً مع أي تعديل في الشيت */
function onEdit(e) {
  awBump_();
}

/** للإضافة/الحذف (صفوف، أوراق، لصق كبير). شغّلي setupTriggers مرة وحدة. */
function awOnChange(e) {
  awBump_();
}

/** شغّليها مرة وحدة: تجهّز التحديث التلقائي + الإيميل اليومي + صفحة الإعدادات */
function setupTriggers() {
  awOwnerOnly_();
  const ss = SpreadsheetApp.getActive();
  ScriptApp.getProjectTriggers().forEach(function (t) {
    if (['awOnChange', 'awSendDue'].indexOf(t.getHandlerFunction()) > -1) ScriptApp.deleteTrigger(t);
  });
  ScriptApp.newTrigger('awOnChange').forSpreadsheet(ss).onChange().create();
  ScriptApp.newTrigger('awSendDue').timeBased().everyDays(1).atHour(8).inTimezone(ss.getSpreadsheetTimeZone()).create();
  awSettingsSheet_();
  awTidySettings_();
  awLogSheet_();
  awSecret_();
  awBump_();
}

/* =====================================================================
 *  طلب النشر الشهري لفريق التواصل الداخلي
 *  إيميل واحد لكل شهر فيه جدول التوعيات (تاريخ النشر · التوعية · وسيلة النشر)
 * ===================================================================== */

const AW_SET = 'إعدادات التنبيهات';
const AW_LOG = 'سجل طلبات التصميم';
const AW_MON = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];

function onOpen() {
  SpreadsheetApp.getUi().createMenu('منصة التوعية')
    .addItem('معاينة طلب الشهر القادم (يوصلني أنا)', 'awSendTest')
    .addItem('معاينة طلب ورشة (اختيار - يوصلني أنا)', 'awSendTestWorkshop')
    .addItem('تجهيز طلبات النشر المستحقة الآن', 'awSendDueManual')
    .addSeparator()
    .addItem('إنشاء نموذج استبيان قياس الأثر', 'awBuildSurvey')
    .addItem('ترتيب صفحة الإعدادات', 'awTidySettingsMenu_')
    .addItem('تجهيز التنبيهات (مرة وحدة)', 'setupTriggers')
    .addToUi();
}


const AW_SET_ROWS = [
  ['إيميل التواصل الداخلي', '', 'إيميل فريق التواصل (أو أكثر من إيميل، افصلي بينهم بفاصلة)'],
  ['التحية', 'الزملاء في فريق التواصل،', 'أول سطر في الإيميل'],
  ['نسخة (CC)', '', 'إيميلات النسخة، افصلي بينهم بفاصلة'],
  ['كم يوم قبل بداية الشهر', 5, 'يتجهز طلب الشهر قبل بدايته بهذا العدد من الأيام'],
  ['أنواع التوعية', 'بريد، شاشات', 'كلمات من عمود «نوع التوعية». حملة التصيّد ما تنرسل أبداً'],
  ['طريقة الإرسال', 'مسودة', 'مسودة = يتجهز في Gmail كمسودة تراجعينها وترسلينها / إرسال مباشر = ينرسل لحاله'],
  ['إيميل قسم التدريب', '', 'إيميل قسم التدريب اللي يوصله طلب تجهيز الورشة'],
  ['تحية قسم التدريب', 'الزملاء في قسم التدريب،', 'أول سطر في إيميل الورشة، مثلاً: الأستاذ/ة …،'],
  ['نسخة التدريب (CC)', '', 'اختياري'],
  ['كم يوم قبل الورشة', 14, 'يتجهز طلب الورشة قبل موعدها بهذا العدد من الأيام'],
  ['تفعيل الإرسال', 'نعم', 'نعم / لا'],
  ['التوقيع', 'فريق الأمن السيبراني', 'آخر سطر في الإيميل'],
  ['إيميلات المشرفين', '', 'إيميلك أنتِ (أدمن: كل شي + تعديل). رابط واحد للمنصة، والصلاحية حسب الإيميل. افصلي بفاصلة'],
  ['إيميلات العرض', '', 'إيميلات أعضاء سايبر (عرض فقط: اللوحة + الأنشطة للقراءة). افصلي بفاصلة. أي إيميل مو بالقائمتين يُحجب'],
  ['مفتاح المشرف', '', 'اختياري — اتركيه فارغًا. يُستخدم فقط لو حبيتي دخول برمز بدل الإيميل (?k=الرمز)'],
  ['مفتاح العرض', '', 'اختياري — اتركيه فارغًا. يُستخدم فقط لو حبيتي دخول برمز بدل الإيميل'],
  ['رابط مجلد الأدلة', '', 'اختياري: رابط مجلد الأدلة في Google Drive، يظهر في المنصة للأنشطة بدون رابط']
];

/** ترتيب صفحة الإعدادات بأقسام واضحة (§ = عنوان قسم) */

const AW_SET_LAYOUT = [
  ['§', 'الإرسال'],
  ['تفعيل الإرسال'],
  ['طريقة الإرسال'],
  ['التوقيع'],
  ['§', 'فريق التواصل الداخلي — يستلم طلب النشر الشهري'],
  ['إيميل التواصل الداخلي'],
  ['نسخة (CC)'],
  ['التحية'],
  ['أنواع التوعية'],
  ['كم يوم قبل بداية الشهر'],
  ['§', 'فريق التدريب — يستلم طلب تجهيز الورشة'],
  ['إيميل قسم التدريب'],
  ['نسخة التدريب (CC)'],
  ['تحية قسم التدريب'],
  ['كم يوم قبل الورشة'],
  ['§', 'الأدلة'],
  ['رابط مجلد الأدلة'],
  ['§', 'الصلاحيات — رابط واحد للمنصة، الدخول بالإيميل'],
  ['إيميلات المشرفين'],
  ['إيميلات العرض'],
  ['مفتاح المشرف'],
  ['مفتاح العرض']
];

/** يعيد ترتيب صفحة الإعدادات بأقسام، مع الحفاظ على كل القيم المُدخلة */
function awTidySettings_() {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName(AW_SET);
  if (!sh) sh = awSettingsSheet_();
  // القيم الحالية حسب الاسم
  const cur = {};
  sh.getDataRange().getValues().forEach(function (r) { const k = String(r[0]).trim(); if (k && k !== 'الإعداد' && k.indexOf('◀') < 0) cur[k] = { v: r[1], n: r[2] }; });
  // الافتراضيات والشرح
  const def = {}; AW_SET_ROWS.forEach(function (r) { def[r[0]] = { v: r[1], n: r[2] }; });
  def['رابط مجلد الأدلة'] = { v: '', n: 'رابط مجلد Google Drive لأدلة التوعية' };
  // بناء الصفوف
  const out = [['الإعداد', 'القيمة', 'شرح']];
  const sectionRows = [], highlight = [], yellow = { 'إيميل قسم التدريب': 1, 'إيميلات المشرفين': 1, 'إيميلات العرض': 1 };
  AW_SET_LAYOUT.forEach(function (row) {
    if (row[0] === '§') { out.push(['◀ ' + row[1], '', '']); sectionRows.push(out.length); return; }
    const label = row[0];
    const val = cur[label] ? cur[label].v : (def[label] ? def[label].v : '');
    const note = def[label] ? def[label].n : (cur[label] ? cur[label].n : '');
    out.push([label, val, note]);
    if (yellow[label]) highlight.push(out.length);
  });
  // إعدادات قديمة غير مذكورة بالتخطيط (نحافظ عليها)
  const known = {}; AW_SET_LAYOUT.forEach(function (r) { if (r[0] !== '§') known[r[0]] = 1; });
  const extra = Object.keys(cur).filter(function (k) { return !known[k]; });
  if (extra.length) { out.push(['◀ أخرى', '', '']); sectionRows.push(out.length); extra.forEach(function (k) { out.push([k, cur[k].v, cur[k].n || '']); }); }
  // إعادة الكتابة
  const maxR = sh.getMaxRows(), maxC = Math.max(sh.getMaxColumns(), 3);
  sh.getRange(1, 1, maxR, maxC).breakApart();
  sh.clearContents();
  sh.setRightToLeft(true);
  sh.getRange(1, 1, out.length, 3).setValues(out);
  sh.getRange(1, 1, 1, 3).setFontWeight('bold').setBackground('#e0f2fe');
  sh.setFrozenRows(1);
  sectionRows.forEach(function (rn) { sh.getRange(rn, 1, 1, 3).merge().setBackground('#0f2a43').setFontColor('#ffffff').setFontWeight('bold').setHorizontalAlignment('right'); });
  highlight.forEach(function (rn) { sh.getRange(rn, 2).setBackground('#fff7cc'); });
  sh.setColumnWidths(1, 1, 250); sh.setColumnWidths(2, 1, 330); sh.setColumnWidths(3, 1, 470);
  return sh;
}

function awTidySettingsMenu_() {
  awOwnerOnly_();
  awSettingsSheet_();
  awTidySettings_();
  SpreadsheetApp.getUi().alert('تم ترتيب صفحة الإعدادات بأقسام، وكل القيم محفوظة.');
}

function awSettingsSheet_() {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName(AW_SET);
  if (!sh) {
    sh = ss.insertSheet(AW_SET);
    sh.setRightToLeft(true);
    sh.getRange(1, 1, 1, 3).setValues([['الإعداد', 'القيمة', 'شرح']]).setFontWeight('bold').setBackground('#e0f2fe');
    sh.setColumnWidths(1, 1, 240); sh.setColumnWidths(2, 1, 300); sh.setColumnWidths(3, 1, 460);
  }
  // حذف إعدادات النسخة القديمة
  const old = ['كم يوم قبل موعد النشر', 'آخر موعد لتسليم التصميم (يوم قبل النشر)'];
  let v = sh.getDataRange().getValues();
  for (let i = v.length - 1; i >= 1; i--) if (old.indexOf(String(v[i][0]).trim()) > -1) sh.deleteRow(i + 1);
  // إضافة الإعدادات الناقصة
  v = sh.getDataRange().getValues();
  const have = v.map(function (r) { return String(r[0]).trim(); });
  AW_SET_ROWS.forEach(function (r) { if (have.indexOf(r[0]) < 0) sh.appendRow(r); });
  v = sh.getDataRange().getValues();
  v.forEach(function (r, i) { if (String(r[0]).trim() === 'إيميل التواصل الداخلي') sh.getRange(i + 1, 2).setBackground('#fff7cc'); });
  return sh;
}

function awLogSheet_() {
  const ss = SpreadsheetApp.getActive();
  let sh = ss.getSheetByName(AW_LOG);
  if (!sh) {
    sh = ss.insertSheet(AW_LOG);
    sh.setRightToLeft(true);
    sh.appendRow(['تاريخ الإرسال', 'العنوان', 'نوع التوعية', 'موعد النشر', 'أُرسل إلى', 'الورقة', 'المفتاح', 'الطريقة', 'الشهر']);
    sh.getRange('A1:I1').setFontWeight('bold').setBackground('#e0f2fe');
    sh.setFrozenRows(1);
  } else if (sh.getLastColumn() < 9) {
    sh.getRange(1, 8, 1, 2).setValues([['الطريقة', 'الشهر']]).setFontWeight('bold').setBackground('#e0f2fe');
  }
  return sh;
}

function awSettings_() {
  const v = awSettingsSheet_().getDataRange().getValues();
  const get = function (label) { const r = v.find(function (x) { return String(x[0]).trim() === label; }); return r ? r[1] : ''; };
  return {
    to: String(get('إيميل التواصل الداخلي')).trim(),
    greet: String(get('التحية') || 'الزملاء في فريق التواصل،').trim(),
    cc: String(get('نسخة (CC)')).trim(),
    days: Number(get('كم يوم قبل بداية الشهر')) || 5,
    types: String(get('أنواع التوعية') || 'الكل').split(/[،,]/).map(function (x) { return x.trim(); }).filter(String),
    draft: !/مباشر/.test(String(get('طريقة الإرسال'))),
    on: !/^(لا|no|false)$/i.test(String(get('تفعيل الإرسال')).trim()),
    sign: String(get('التوقيع') || 'فريق الأمن السيبراني'),
    trainTo: String(get('إيميل قسم التدريب')).trim(),
    trainCc: String(get('نسخة التدريب (CC)')).trim(),
    trainGreet: String(get('تحية قسم التدريب') || 'الزملاء في قسم التدريب،').trim(),
    wsDays: Number(get('كم يوم قبل الورشة')) || 14
  };
}


/** يقرأ أنشطة الخطة السنوية (القالب العربي أو الإنجليزي) */
function awPlanRows_() {
  const ss = SpreadsheetApp.getActive();
  const tz = ss.getSpreadsheetTimeZone();
  const out = [];
  [AW_PLAN].forEach(function (name) {
    const ps = awSheet_(name), sh = ps.sh;
    if (!sh || sh.getLastRow() < 2) return;
    const v = sh.getDataRange().getValues();
    const d = sh.getDataRange().getDisplayValues();
    const tr = function (x) { return ps.en ? awAr_(x) : x; };
    const h = v[0].map(function (x) { return String(tr(x)).trim(); });
    const c = function (n) { return h.indexOf(n); };
    for (let i = 1; i < v.length; i++) {
      const title = c('العنوان') > -1 ? String(tr(v[i][c('العنوان')])).trim() : '';
      const dt = c('التاريخ') > -1 ? v[i][c('التاريخ')] : '';
      if (!title || !(dt instanceof Date)) continue;
      const g = function (n) { return c(n) > -1 ? String(tr(d[i][c(n)])) : ''; };
      const iso = Utilities.formatDate(dt, tz, 'yyyy-MM-dd');
      out.push({
        sheet: name, title: title, iso: iso, month: iso.slice(0, 7),
        nice: Utilities.formatDate(dt, tz, 'd-MMM-yyyy'),
        type: g('نوع التوعية'), status: g('الحالة'), link: g('رابط المرجع'), audience: g('الفئة المستهدفة'),
        content: c('المحتوى الجاهز') > -1 ? String(d[i][c('المحتوى الجاهز')]).trim() : '',
        key: name + '|' + title + '|' + iso
      });
    }
  });
  return out.sort(function (a, b) { return a.iso < b.iso ? -1 : 1; });
}


/** حملة التصيّد يسويها فريق الأمن السيبراني بنفسه وتبقى سرّية، فما تنرسل للتواصل الداخلي */
function awIsSecret_(p) {
  return /تصي[ّ]?د/.test(p.type) && /حملة/.test(p.type + ' ' + p.title);
}

function awAddDays_(iso, n) {
  const t = new Date(Date.parse(iso + 'T00:00:00Z') + n * 864e5);
  return Utilities.formatDate(t, 'UTC', 'yyyy-MM-dd');
}

/** الأنشطة اللي تنرسل للتواصل الداخلي، مجمعة حسب الشهر */
function awMonths_(set) {
  const all = set.types.indexOf('الكل') > -1;
  const m = {};
  awPlanRows_().forEach(function (p) {
    if (awIsSecret_(p)) return;
    if (/منجز|مكتمل|منشور|نُشر|نشر|مغلق|ملغ|موقوف|متوقف|مؤجل/.test(p.status)) return;
    if (!all && !set.types.some(function (t) { return p.type.indexOf(t) > -1; })) return;
    (m[p.month] = m[p.month] || []).push(p);
  });
  return m;
}

function awMedium_(type) {
  if (/بريد/.test(type)) return 'البريد الإلكتروني';
  if (/شاش/.test(type)) return 'الشاشات الداخلية';
  return type;
}


/** محاور الورشة من ورقة «محاور الورش»: [المحور, الهدف من المحور] */
function awWsTopicsFor_(title) {
  const ps = awSheet_(AW_WS_SHEET), sh = ps.sh;
  if (!sh || sh.getLastRow() < 2) return [];
  const v = sh.getDataRange().getDisplayValues().map(function (row, i) {
    return row.map(function (x) { if (!ps.en) return x; if (i === 0 && String(x).trim() === 'Workshop') return 'الورشة'; return awAr_(x); });
  });
  const h = v[0].map(function (x) { return String(x).trim(); });
  const cw = h.indexOf('الورشة'), ct = h.indexOf('المحور'), cg = h.indexOf('الهدف من المحور');
  const out = [];
  for (let i = 1; i < v.length; i++) if (String(v[i][cw]).trim() === String(title).trim() && v[i][ct]) out.push([String(v[i][ct]).trim(), cg > -1 ? String(v[i][cg]).trim() : '']);
  return out;
}


/** الورش القادمة اللي قرب موعدها ولسا ما انرسل لها طلب */
function awWorkshopsDue_(set, sentKeys) {
  const ss = SpreadsheetApp.getActive();
  const today = Utilities.formatDate(new Date(), ss.getSpreadsheetTimeZone(), 'yyyy-MM-dd');
  return awPlanRows_().filter(function (p) {
    if (!/ورش/.test(p.type)) return false;
    if (/منجز|مكتمل|منشور|نُشر|نشر|مغلق|ملغ|موقوف|متوقف|مؤجل/.test(p.status)) return false;
    if (sentKeys[p.key]) return false;
    if (today < awAddDays_(p.iso, -set.wsDays) || today > p.iso) return false;
    return true;
  });
}


function awWorkshopMail_(p, set, to, cc, test) {
  const topicNames = awWsTopicsFor_(p.title);
  const list = topicNames.length ?
    '<ul style="font-size:14px;line-height:1.95;margin:8px 0;padding-inline-start:20px">' +
    topicNames.map(function (x) { const t = x[0], d = x[1]; return '<li style="margin:5px 0"><b>' + awEsc_(t) + '</b>' + (d ? ' — <span style="color:#45586c">' + awEsc_(d) + '</span>' : '') + '</li>'; }).join('') + '</ul>' : '';
  const html =
    '<div dir="rtl" style="font-family:Arial,Tahoma,sans-serif;font-size:14px;color:#000">' +
    (test ? '<p style="background:#fff7cc;padding:8px 12px">هذي معاينة لك، ما انرسلت لقسم التدريب.</p>' : '') +
    '<p>' + awEsc_(set.trainGreet) + '</p>' +
    '<p>تحية طيبة وبعد،</p>' +
    '<p>ضمن برنامج التوعية بالأمن السيبراني لعام ' + p.iso.slice(0, 4) + '، لدينا جلسة توعية قادمة (ورشة) نأمل التكرم بتجهيزها وتنسيق موعدها:</p>' +
    '<table style="border-collapse:collapse;width:100%;background:#f4f9fd;border-radius:10px;font-size:14px" dir="rtl">' +
    '<tr><td style="padding:8px 12px;color:#5b7489;border-bottom:1px solid #e3eef7">الورشة</td><td style="padding:8px 12px;font-weight:bold;border-bottom:1px solid #e3eef7">' + awEsc_(p.title) + '</td></tr>' +
    '<tr><td style="padding:8px 12px;color:#5b7489;border-bottom:1px solid #e3eef7">الفئة المستهدفة</td><td style="padding:8px 12px;font-weight:bold;border-bottom:1px solid #e3eef7">' + awEsc_(p.audience) + '</td></tr>' +
    '<tr><td style="padding:8px 12px;color:#5b7489">الموعد المقترح</td><td style="padding:8px 12px;font-weight:bold">' + awEsc_(p.nice) + '</td></tr>' +
    '</table>' +
    (topicNames.length ? '<p>وتغطي الجلسة المحاور التالية:</p>' + list : '') +
    awDoneBtn_(p, test, 'تم تجهيز الورشة') +
    '<p>شاكرين لكم تعاونكم،</p>' +
    '<p>' + awEsc_(set.sign) + '</p></div>';
  const subject = (test ? '[معاينة] ' : '') + 'طلب تجهيز ورشة توعية : ' + p.title + ' – ' + p.nice;
  const plain = 'طلب تجهيز ورشة: ' + p.title + ' - الموعد: ' + p.nice;
  const opt = { htmlBody: html };
  if (cc) opt.cc = cc;
  if (set.draft && !test) GmailApp.createDraft(to, subject, plain, opt);
  else GmailApp.sendEmail(to, subject, plain, opt);
}

/** يُشغَّل كل يوم الساعة 8 الصبح: يجهّز طلب الشهر اللي قرّب */

function awSendDue(e) {
  if (!(e && e.triggerUid)) awOwnerOnly_();
  const set = awSettings_();
  if (!set.on || !set.to) return 0;
  const ss = SpreadsheetApp.getActive();
  const today = Utilities.formatDate(new Date(), ss.getSpreadsheetTimeZone(), 'yyyy-MM-dd');
  const log = awLogSheet_();
  let n = 0;
  const doneMonths = {}, sentKeys = {};
  log.getDataRange().getValues().slice(1).forEach(function (r) { if (r[8]) doneMonths[String(r[8])] = true; if (r[6]) sentKeys[String(r[6])] = true; });
  // طلبات الورش لقسم التدريب
  if (set.trainTo) {
    awWorkshopsDue_(set, sentKeys).forEach(function (p) {
      awWorkshopMail_(p, set, set.trainTo, set.trainCc, false);
      log.appendRow([new Date(), p.title, p.type, p.nice, set.trainTo, p.sheet, p.key, set.draft ? 'مسودة' : 'أُرسل', '']);
      n++;
    });
  }
  const months = awMonths_(set);
  Object.keys(months).sort().forEach(function (mk) {
    if (doneMonths[mk]) return;
    const first = mk + '-01';
    const last = awAddDays_(awAddDays_(first, 32).slice(0, 7) + '-01', -1);
    if (today < awAddDays_(first, -set.days) || today > last) return;
    const rows = months[mk];
    awMail_(mk, rows, set, set.to, set.cc, false);
    const how = set.draft ? 'مسودة' : 'أُرسل';
    rows.forEach(function (p) { log.appendRow([new Date(), p.title, p.type, p.nice, set.to, p.sheet, p.key, how, mk]); });
    n++;
  });
  if (n) awBump_();
  return n;
}

function awSendDueManual() {
  awOwnerOnly_();
  const set = awSettings_();
  const ui = SpreadsheetApp.getUi();
  if (!set.to) { ui.alert('اكتبي إيميل التواصل الداخلي في ورقة «' + AW_SET + '» أول.'); return; }
  const n = awSendDue();
  ui.alert(n ? (set.draft ? 'تجهّزت ' + n + ' مسودة في Gmail (طلبات نشر + ورش). افتحي المسودات (Drafts) وراجعيها وأرسليها.' : 'انرسل ' + n + ' طلب.') : 'ما فيه طلبات مستحقة الحين.');
}

/** معاينة طلب الشهر القادم: يوصلك أنتِ بس */
function awSendTest() {
  awOwnerOnly_();
  const set = awSettings_();
  const me = Session.getEffectiveUser().getEmail();
  const today = Utilities.formatDate(new Date(), SpreadsheetApp.getActive().getSpreadsheetTimeZone(), 'yyyy-MM-dd');
  const months = awMonths_(set);
  const mk = Object.keys(months).sort().filter(function (k) { return k >= today.slice(0, 7); })[0];
  if (!mk) { SpreadsheetApp.getUi().alert('ما لقيت أنشطة قادمة في الخطة السنوية.'); return; }
  awMail_(mk, months[mk], set, me, '', true);
  SpreadsheetApp.getUi().alert('انرسلت لـ ' + me + ' معاينة طلب نشر شهر ' + AW_MON[Number(mk.slice(5, 7)) - 1] + ' ' + mk.slice(0, 4));
}

/** معاينة طلب ورشة (تختارينها): يوصلك أنتِ بس */
function awSendTestWorkshop() {
  awOwnerOnly_();
  const set = awSettings_();
  const ui = SpreadsheetApp.getUi();
  const me = Session.getEffectiveUser().getEmail();
  const ws = awPlanRows_().filter(function (x) { return /ورش/.test(x.type); });
  if (!ws.length) { ui.alert('ما لقيت ورش في الخطة السنوية.'); return; }
  let list = 'اكتبي رقم الورشة لمعاينتها (المعاينة توصلك إنتِ فقط، ما تنرسل لأحد):\n\n';
  ws.forEach(function (p, i) { list += (i + 1) + ') ' + p.title + ' — ' + p.nice + '\n'; });
  list += '\nأو اتركيه فارغًا لأقرب ورشة قادمة.';
  const resp = ui.prompt('معاينة ورشة', list, ui.ButtonSet.OK_CANCEL);
  if (resp.getSelectedButton() !== ui.Button.OK) return;
  const txt = String(resp.getResponseText() || '').trim();
  let p = null;
  if (txt) { const n = parseInt(txt, 10); if (n >= 1 && n <= ws.length) p = ws[n - 1]; }
  if (!p) {
    const today = Utilities.formatDate(new Date(), SpreadsheetApp.getActive().getSpreadsheetTimeZone(), 'yyyy-MM-dd');
    p = ws.filter(function (x) { return x.iso >= today; })[0] || ws[0];
  }
  awWorkshopMail_(p, set, me, '', true);
  ui.alert('انرسلت لـ ' + me + ' معاينة طلب ورشة: ' + p.title);
}

/** يُنشئ نموذج Google Form لاستبيان قياس الأثر بالأسئلة الخمسة، ويحفظ رابطه */

/** يُنشئ نموذج Google Form لاستبيان قياس الوعي من ورقة «استبيان الوعي»، ويحفظ رابطه.
 *  كل صف: السؤال، والخيارات مفصولة بـ « / ». */
function awBuildSurvey() {
  awOwnerOnly_();
  const ps = awSheet_(AW_SURVEY), sh = ps.sh;
  const qs = [];
  if (sh && sh.getLastRow() > 1) {
    const v = sh.getDataRange().getDisplayValues();
    const h = v[0].map(function (x) { return String(ps.en ? awAr_(x) : x).trim(); });
    const cq = h.indexOf('السؤال'), co = h.indexOf('الخيارات');
    for (let i = 1; i < v.length; i++) {
      const q = cq > -1 ? String(v[i][cq]).trim() : '';
      if (!q) continue;
      const opts = co > -1 ? String(v[i][co]).split('/').map(function (s) { return s.trim(); }).filter(String) : [];
      qs.push([q, opts]);
    }
  }
  if (!qs.length) { SpreadsheetApp.getUi().alert('اكتبي الأسئلة وخياراتها في ورقة «' + AW_SURVEY + '» أول.'); return; }
  const form = FormApp.create(ps.en ? 'Cybersecurity Awareness Survey' : 'استبيان قياس الوعي بالأمن السيبراني');
  form.setDescription(ps.en ? 'This short survey measures cybersecurity awareness and helps improve the awareness program. Answers are confidential.' : 'يهدف هذا الاستبيان القصير إلى قياس مستوى الوعي بالأمن السيبراني وتطوير برنامج التوعية. الإجابات سرية ولا تتطلب ذكر الاسم.');
  form.setCollectEmail(false).setProgressBar(false);
  qs.forEach(function (x) {
    if (x[1].length) form.addMultipleChoiceItem().setTitle(x[0]).setChoiceValues(x[1]).setRequired(true);
    else form.addParagraphTextItem().setTitle(x[0]);
  });
  const url = form.getPublishedUrl();
  PropertiesService.getScriptProperties().setProperty('aw_survey_url', url);
  awBump_();
  SpreadsheetApp.getUi().alert('تم إنشاء نموذج الاستبيان ✅\n\nرابط المشاركة (يُرسل للموظفين، ويُضاف تلقائياً لطلب نشر الاستبيان):\n' + url + '\n\nرابط التعديل:\n' + form.getEditUrl());
  return url;
}


function awEsc_(s) {
  return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
    return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
  });
}

/** يجيب ملفات Drive من عمود «رابط المرجع» عشان تنرفق */
function awAttachments_(rows) {
  const files = [];
  rows.forEach(function (p) {
    const m = String(p.link || '').match(/(?:\/d\/|[?&]id=)([-\w]{20,})/);
    if (!m) return;
    try { files.push(DriveApp.getFileById(m[1]).getBlob()); } catch (e) {}
  });
  return files;
}

function awMail_(mk, rows, set, to, cc, test) {
  const monthName = AW_MON[Number(mk.slice(5, 7)) - 1];
  const year = mk.slice(0, 4);
  const url = awUrl_();
  const addBtn = url && !test;
  const surveyUrl = PropertiesService.getScriptProperties().getProperty('aw_survey_url') || '';
  const blocks = rows.map(function (p) {
    const heading = 'توعية أمنية | ' + p.title;
    const body = p.content;
    const cta = (surveyUrl && /استبيان/.test(heading))
      ? '<div style="margin-top:10px"><a href="' + surveyUrl + '" style="background:#2563eb;color:#fff;padding:9px 18px;border-radius:7px;text-decoration:none;font-weight:bold;font-size:13px;display:inline-block">ابدأ الاستبيان</a></div>'
      : '';
    const btn = addBtn
      ? '<div style="margin-top:10px"><a href="' + url + '?done=' + awToken_(p.key) + '" style="background:#16a34a;color:#fff;padding:9px 18px;border-radius:7px;text-decoration:none;font-weight:bold;font-size:13px;display:inline-block">&#10003; تم النشر</a></div>'
      : '';
    return '<div style="border:1px solid #e3eef7;border-radius:12px;margin:14px 0;overflow:hidden">' +
      '<div style="background:#0f2a43;color:#fff;padding:10px 14px;font-weight:bold;font-size:14.5px">' + awEsc_(heading) + '</div>' +
      '<div style="padding:12px 14px">' +
      (body ? '<div style="font-size:14px;line-height:1.9;color:#1a2a3a;background:#f7fafd;border-radius:8px;padding:10px 12px;margin:0 0 12px">' + awEsc_(body) + '</div>' : '') +
      '<div style="font-size:12.5px;color:#5b7489">تاريخ النشر: <b style="color:#0f2a43">' + awEsc_(p.nice) + '</b> &nbsp;·&nbsp; وسيلة النشر: <b style="color:#0f2a43">' + awEsc_(awMedium_(p.type)) + '</b></div>' +
      cta + btn +
      '</div></div>';
  }).join('');
  const html =
    '<div dir="rtl" style="font-family:Arial,Tahoma,sans-serif;font-size:14px;color:#000">' +
    (test ? '<p style="background:#fff7cc;padding:8px 12px">هذي معاينة لكِ، ما انرسلت لفريق التواصل الداخلي.</p>' : '') +
    '<p>' + awEsc_(set.greet) + '</p>' +
    '<p>تحية طيبة وبعد،</p>' +
    '<p>فيما يلي التوعيات الأمنية الخاصة بشهر ' + monthName + ' بعناوينها ومحتواها، ونأمل التكرم بتصميمها ونشرها وفق المواعيد الموضّحة أدناه:</p>' +
    blocks +
    (addBtn ? '<p style="font-size:12px;color:#5b7489">بعد نشر كل توعية، الضغط على «&#10003; تم النشر» المقابلة لها يحدّث حالتها في منصة التوعية تلقائياً إلى «مكتمل».</p>' : '') +
    '<p>شاكرين لكم تعاونكم،</p>' +
    '<p>' + awEsc_(set.sign) + '</p></div>';
  const subject = (test ? '[معاينة] ' : '') + 'طلب تصميم ونشر : التوعيات الأمنية لشهر ' + monthName + ' ' + year;
  const plain = 'طلب تصميم ونشر التوعيات الأمنية لشهر ' + monthName + ' ' + year;
  const opt = { htmlBody: html, attachments: awAttachments_(rows) };
  if (cc) opt.cc = cc;
  if (set.draft && !test) GmailApp.createDraft(to, subject, plain, opt);
  else GmailApp.sendEmail(to, subject, plain, opt);
}