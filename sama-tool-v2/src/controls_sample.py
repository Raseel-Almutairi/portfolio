"""Sample content per control (fictional): short topic (English, Arabic), what proves it, evidence documents."""
C = {
# 3.1.1 Cyber Security Governance
"3.1.1.1": ("Committee mandated by the board", "لجنة أمن سيبراني بتفويض من المجلس",
    "the board formed the cyber security committee and gave it a written mandate",
    ["Board resolution 2/2024 forming the cyber security committee", "Committee mandate letter signed by the Board Chairman"]),
"3.1.1.2": ("Independent committee chair", "رئيس اللجنة مستقل",
    "the committee is chaired by the Chief Risk Officer, who sits outside IT and operations",
    ["Board resolution 3/2024 appointing the Chief Risk Officer as committee chair", "Organization chart showing the CRO reporting to the CEO"]),
"3.1.1.3 a": ("Senior managers on the committee", "عضوية كبار المدراء في اللجنة",
    "the COO, CIO, Chief Compliance Officer and heads of retail and corporate banking are named members and attend",
    ["Committee membership list in the charter (section 4)", "Attendance sheets for meetings 1 to 4 of 2026"]),
"3.1.1.3 b": ("CISO on the committee", "عضوية مدير الأمن السيبراني",
    "the CISO is a voting member and presents the cyber security report at every meeting",
    ["Committee charter section 4: CISO as member", "Meeting minutes 1 to 4 of 2026 with the CISO report as a standing item"]),
"3.1.1.3 c": ("Internal audit as observer", "المراجعة الداخلية بصفة مراقب",
    "the Chief Audit Executive attends as an observer without voting rights",
    ["Committee charter section 4.3: internal audit as observer", "Attendance sheets marking internal audit as observer"]),
"3.1.1.4 a": ("Charter: committee objectives", "الميثاق: أهداف اللجنة",
    "the approved charter sets out five committee objectives linked to the cyber security strategy",
    ["Cyber Security Committee Charter v2.0, section 2: objectives", "Board approval of the charter, 12 Feb 2026"]),
"3.1.1.4 b": ("Charter: roles and responsibilities", "الميثاق: الأدوار والمسؤوليات",
    "the charter defines the duties of the chair, members, secretary and observer",
    ["Cyber Security Committee Charter v2.0, section 5: roles and responsibilities", "Signed acknowledgement of the charter by each member"]),
"3.1.1.4 c": ("Charter: quorum", "الميثاق: الحد الأدنى للحضور",
    "the charter sets a quorum of the chair plus half of the members, and every 2026 meeting met it",
    ["Cyber Security Committee Charter v2.0, section 6.2: quorum", "Quorum check recorded in minutes 1 to 4 of 2026"]),
"3.1.1.4 d": ("Charter: meets at least quarterly", "الميثاق: اجتماع ربع سنوي على الأقل",
    "the charter requires quarterly meetings and the committee met four times in 2026 as planned",
    ["Cyber Security Committee Charter v2.0, section 6.1: meeting frequency", "Committee meeting calendar 2026 and minutes of the four meetings"]),
"3.1.1.5": ("Cyber security function exists", "وجود إدارة للأمن السيبراني",
    "a cyber security department of 14 staff operates under an approved structure",
    ["Approved organization structure of the Cyber Security Department", "Department mandate approved by the CEO"]),
"3.1.1.6": ("Independent from IT", "استقلال الأمن السيبراني عن تقنية المعلومات",
    "cyber security has its own reporting line, its own budget line and staff evaluations done outside IT",
    ["Organization chart: Cyber Security reports outside the CIO", "2026 budget with a separate cyber security cost center", "Staff evaluation forms signed by the CISO and CRO"]),
"3.1.1.7": ("Reports to the CEO or a control function", "الارتباط بالرئيس التنفيذي أو إدارة رقابية",
    "the CISO reports directly to the Chief Risk Officer, a control function",
    ["Organization chart approved by the board", "CISO job description: reporting line to the CRO"]),
"3.1.1.8": ("Full-time CISO at senior level", "مدير أمن سيبراني متفرغ بمستوى إدارة عليا",
    "a full-time CISO is appointed at senior management grade",
    ["CISO appointment letter (grade: senior management)", "HR record confirming full-time employment"]),
"3.1.1.9 a": ("CISO is Saudi", "مدير الأمن السيبراني سعودي الجنسية",
    "the appointed CISO holds Saudi nationality",
    ["Copy of the CISO national ID kept by HR", "HR nationality confirmation letter"]),
"3.1.1.9 b": ("CISO is qualified", "مؤهلات مدير الأمن السيبراني",
    "the CISO has 15 years of experience and holds CISSP and CISM",
    ["CISO CV and CISSP and CISM certificates", "Fit and proper assessment by HR and Compliance"]),
"3.1.1.9 c": ("SAMA no objection for the CISO", "عدم ممانعة ساما على تعيين المدير",
    "SAMA issued its no objection before the CISO started",
    ["SAMA no objection letter for the CISO appointment", "Request letter sent to SAMA with the candidate file"]),
"3.1.1.10": ("Sufficient cyber security budget", "ميزانية كافية للأمن السيبراني",
    "the board approved the 2026 cyber security budget as a separate line and the committee tracks spending each quarter",
    ["Board resolution 4/2026 approving the 2026 cyber security budget", "Budget breakdown by project and run cost", "Quarterly spend report to the committee, Q3 2026"]),
}
# 3.1.2 Strategy
C.update({
"3.1.2.1": ("Strategy defined and executed", "استراتيجية معرّفة ومنفذة", "the 2025-2027 strategy was approved by the board, is reviewed every year and 9 of its 12 initiatives for 2026 are on track", ["Cyber Security Strategy 2025-2027 v2.0 (Board approval, Feb 2026)", "Strategy progress report to the committee, Q3 2026"]),
"3.1.2.2 a": ("Aligned with bank objectives", "متوافقة مع أهداف البنك", "each strategy goal is mapped to a goal in the bank's corporate strategy 2025-2027", ["Strategy section 3: mapping table to the corporate strategy", "Strategy Office sign-off on the alignment"]),
"3.1.2.2 b": ("Aligned with legal and regulatory needs", "متوافقة مع المتطلبات النظامية", "the strategy lists SAMA CSF, PDPL and the NCA requirements that apply, with an initiative for each gap", ["Strategy section 4: regulatory requirements register", "Compliance department review memo, Jan 2026"]),
"3.1.2.2 c": ("Aligned with the banking sector strategy", "متوافقة مع استراتيجية القطاع البنكي", "the strategy was checked against the banking sector cyber security strategy and the sector priorities are covered", ["Strategy annex B: comparison with the banking sector strategy", "Committee minutes 1/2026 noting the alignment"]),
"3.1.2.3 a": ("States the value of cyber security", "توضح أهمية الأمن السيبراني", "the strategy opens with the business case: customer trust, service continuity and regulatory standing", ["Strategy section 1: importance and benefits", "Board presentation of the strategy, Feb 2026"]),
"3.1.2.3 b": ("Defines the target future state", "تحدد الوضع المستهدف", "the target state for 2027 is set as level 4 in detection and response and level 3 everywhere else", ["Strategy section 5: target state and maturity targets", "Current versus target maturity gap analysis"]),
"3.1.2.3 c": ("Initiatives with timelines", "مبادرات بجدول زمني", "12 initiatives are listed with owner, budget and quarter of delivery", ["Strategy roadmap 2025-2027 with owners and dates", "Initiative tracker in the PMO system"]),
})
# 3.1.3 Policy
C.update({
"3.1.3.1": ("Policy approved and communicated", "سياسة معتمدة ومعمّمة", "the Cyber Security Policy v4.1 was approved by the board and sent to all staff by email and the intranet", ["Cyber Security Policy v4.1 (Board approval, Mar 2026)", "Intranet announcement and all-staff email, Mar 2026"]),
"3.1.3.2": ("Periodic policy review", "مراجعة دورية للسياسة", "the policy is reviewed every year under the document review procedure, last in March 2026", ["Document Review Procedure v1.2", "Policy review log with changes and approvals, 2024 to 2026"]),
"3.1.3.3 a": ("Input to other bank policies", "مرجع لسياسات البنك الأخرى", "the HR, finance and IT policies refer to the cyber security policy and were updated after it", ["HR policy section 7 and IT policy section 3 referring to the cyber security policy", "Policy owners' confirmation memo, Apr 2026"]),
"3.1.3.3 b": ("Supported by standards and procedures", "مدعومة بمعايير وإجراءات", "18 standards and 26 procedures support the policy, including the password and firewall standards", ["Cyber security document library index (18 standards, 26 procedures)", "Password Standard v2.0 and Firewall Standard v1.4"]),
"3.1.3.3 c": ("Based on recognized standards", "مبنية على معايير معترف بها", "the policy is mapped to ISO 27001 and NIST CSF controls", ["Policy annex A: mapping to ISO 27001 and NIST CSF", "Review by the external advisor, 2025"]),
"3.1.3.3 d": ("Communicated to stakeholders", "معمّمة على الأطراف المعنية", "the policy was shared with staff, the board and key vendors, and receipt is recorded", ["Staff acknowledgement report from the HR system (96%)", "Vendor communication letters for 36 critical vendors"]),
"3.1.3.4 a": ("Defines cyber security", "تعريف الأمن السيبراني", "the policy defines cyber security in its first section using the SAMA definition", ["Cyber Security Policy v4.1, section 1.2: definitions", "Policy approval minutes"]),
"3.1.3.4 b": ("States objectives and scope", "الأهداف والنطاق", "the policy sets the objectives and covers all staff, systems, branches and third parties", ["Cyber Security Policy v4.1, sections 2 and 3: objectives and scope", "Policy approval minutes"]),
"3.1.3.4 c": ("Board statement of intent", "بيان التزام المجلس", "the policy carries a statement of support signed by the Board Chairman", ["Cyber Security Policy v4.1, foreword signed by the Board Chairman", "Board resolution approving the policy"]),
"3.1.3.4 d": ("Defines responsibilities", "تحديد المسؤوليات", "the policy assigns general duties to all staff and specific duties to the board, committee, CISO and owners", ["Cyber Security Policy v4.1, section 5: responsibilities", "RACI matrix referenced by the policy"]),
"3.1.3.4 e": ("References standards and procedures", "الإشارة للمعايير والإجراءات", "each policy section links to the standard or procedure that details it", ["Cyber Security Policy v4.1, annex C: list of supporting documents", "Document library index"]),
"3.1.3.4 f": ("Classification and protection requirements", "متطلبات التصنيف والحماية", "the policy requires classification of information and protection by its class, applied through the classification standard", ["Information Classification Standard v1.3", "Classification labels applied in the email and document systems"]),
})
# 3.1.4 Roles and responsibilities
C.update({
"3.1.4.1 a": ("Board ensures the budget", "المجلس يضمن الميزانية", "the board approved the 2026 cyber security budget and reviews its use twice a year", ["Board resolution 4/2026 approving the cyber security budget", "Half-year budget review in board minutes, Jul 2026"]),
"3.1.4.1 b": ("Board approves the committee charter", "المجلس يعتمد ميثاق اللجنة", "the board approved the committee charter v2.0", ["Board resolution approving Cyber Security Committee Charter v2.0, 12 Feb 2026", "Signed charter"]),
"3.1.4.1 c": ("Board endorses governance, strategy and policy", "المجلس يصادق على الحوكمة والاستراتيجية والسياسة", "the board endorsed the governance framework, strategy and policy after the committee approved them", ["Board minutes 2/2026 endorsing the three documents", "Committee approval minutes before board endorsement"]),
"3.1.4.2 a": ("Committee monitors risk appetite", "اللجنة تراقب الرغبة في المخاطر", "the committee reviews the cyber risk appetite every quarter and after any major change", ["Cyber risk appetite statement 2026", "Committee minutes with the risk appetite review, Q1 to Q3 2026"]),
"3.1.4.2 b": ("Committee reviews the strategy", "اللجنة تراجع الاستراتيجية", "the committee reviewed the strategy against bank objectives in its first 2026 meeting", ["Committee minutes 1/2026: strategy review", "Strategy update memo approved by the committee"]),
"3.1.4.2 c": ("Committee approves and monitors programs", "اللجنة تعتمد البرامج وتتابعها", "the committee approves the governance, strategy, policy and programs and tracks them through the CISO quarterly report", ["Committee approval log for cyber security documents", "CISO quarterly report to the committee, Q3 2026"]),
"3.1.4.3 a": ("Management embeds security in processes", "الإدارة تدمج الأمن في الإجراءات", "department heads confirm that their procedures include the security requirements that apply", ["Annual procedure attestation signed by department heads, 2026", "Sample of business procedures with security steps"]),
"3.1.4.3 b": ("Management ensures staff comply", "الإدارة تضمن التزام الموظفين", "managers track policy acknowledgement and follow up staff who have not signed", ["Policy acknowledgement report by department", "Follow-up emails from managers to staff who had not signed"]),
"3.1.4.3 c": ("Security duties in job descriptions", "المسؤوليات الأمنية في الأوصاف الوظيفية", "the job descriptions of key positions and of cyber security staff include security duties", ["Updated job descriptions for 22 key positions", "HR confirmation of job description updates"]),
"3.1.4.4 a": ("CISO maintains strategy, policy and architecture", "المدير يطور الاستراتيجية والسياسة والبنية", "the CISO owns and updates the strategy, policy, architecture and risk process", ["CISO job description, section 2", "Document ownership register listing the CISO as owner"]),
"3.1.4.4 b": ("CISO ensures standards and procedures", "المدير يضمن المعايير والإجراءات", "the CISO runs the document library and every standard is approved before use", ["Document library index with approval status", "Standards approval log, 2026"]),
"3.1.4.4 c": ("Risk-based solutions", "حلول مبنية على المخاطر", "security projects are prioritized by risk score covering people, process and technology", ["Cyber security project portfolio ranked by risk", "Committee minutes approving the 2026 portfolio"]),
"3.1.4.4 d": ("CISO develops the team", "المدير يطور فريقه", "each cyber security staff member has a development plan with business-context training", ["Individual development plans for 14 staff", "Training completion report for the cyber security team"]),
"3.1.4.4 e": ("CISO oversees security activities", "المدير يشرف على الأنشطة الأمنية", "the CISO oversees SOC monitoring, compliance monitoring and the security programs, reported monthly", ["Monthly CISO dashboard (SOC, compliance, programs)", "SOC service report, Sep 2026"]),
"3.1.4.4 f": ("CISO runs risk assessments", "المدير يجري تقييم المخاطر", "the cyber security team assessed the risks of 64 critical information assets in 2026", ["Risk assessment reports for critical assets, 2026", "Cyber risk register extract"]),
"3.1.4.4 g": ("CISO supports other functions", "المدير يدعم الإدارات الأخرى", "the team supports classification, project security requirements and security reviews for other departments", ["Classification workshops attendance, 2026", "Security requirements issued for 14 projects"]),
"3.1.4.4 h": ("CISO runs awareness", "المدير يدير برامج التوعية", "the CISO defined and runs the 2026 awareness program", ["Awareness Program 2026 approved by the committee", "Awareness activity report, Q3 2026"]),
"3.1.4.4 i": ("CISO reports KPIs and KRIs", "المدير يرفع مؤشرات الأداء والمخاطر", "the CISO reports KPIs and KRIs on strategy, policy compliance, standards and programs every quarter", ["Quarterly KPI and KRI report to the committee, Q3 2026", "KPI and KRI definitions sheet"]),
"3.1.4.5 a": ("Internal audit performs audits", "المراجعة الداخلية تنفذ التدقيق", "internal audit audited cyber security in 2026 under the approved audit plan", ["Internal audit plan 2026 (Audit Committee approval)", "Internal audit report on cyber security, Oct 2026"]),
"3.1.4.6 a": ("All staff comply", "التزام جميع الموظفين", "staff sign the policy every year and violations go through the disciplinary procedure", ["Annual policy acknowledgement report (96% signed)", "Disciplinary cases log for policy violations, 2026"]),
})
# 3.1.5 Project management
C.update({
"3.1.5.1": ("Security in project methodology", "الأمن ضمن منهجية المشاريع", "the project methodology includes security gates at design, build and go-live", ["Project Management Methodology v3.0, section 6: security gates", "PMO approval of the methodology"]),
"3.1.5.2 a": ("Security objectives in projects", "أهداف أمنية في المشاريع", "each project charter template has a security objectives section, filled in for all 14 projects of 2026", ["Project charter template with security objectives", "Sample of 5 signed project charters"]),
"3.1.5.2 b": ("Security in all project phases", "الأمن في كل مراحل المشروع", "a cyber security analyst is assigned to each project from start to closure", ["Project resource plans naming the security analyst", "Gate review records for 14 projects"]),
"3.1.5.2 c": ("Risk assessment at project start", "تقييم مخاطر في بداية المشروع", "a security risk assessment is done before design and its requirements go into the design", ["Project security risk assessments, 2026", "Design documents with security requirements traced"]),
"3.1.5.2 d": ("Risks in the project risk register", "المخاطر في سجل مخاطر المشروع", "security risks are logged in each project risk register and reviewed at gate meetings", ["Project risk registers with security risks", "Gate meeting minutes reviewing open risks"]),
"3.1.5.2 e": ("Security responsibilities assigned", "تحديد المسؤوليات الأمنية", "the project RACI assigns security tasks to the project manager, analyst and system owner", ["Project RACI template with security tasks", "Sample of completed project RACIs"]),
"3.1.5.2 f": ("Independent security review", "مراجعة أمنية مستقلة", "an independent review is done before go-live, by internal audit or an external tester", ["Independent security review reports for 6 high-risk projects", "Go-live approvals referencing the review"]),
})
# 3.1.6 Awareness
C.update({
"3.1.6.1": ("Awareness program approved and run", "برنامج توعية معتمد ومنفذ", "the 2026 awareness program was approved by the committee and 11 of 12 planned activities were delivered", ["Cyber Security Awareness Program 2026 (committee approval, Jan 2026)", "Awareness activity report, Q3 2026"]),
"3.1.6.2 a": ("Awareness for staff", "توعية الموظفين", "all staff complete the e-learning course and receive monthly awareness messages", ["E-learning completion report (94% of staff)", "Monthly awareness newsletters, Jan to Sep 2026"]),
"3.1.6.2 b": ("Awareness for third parties", "توعية الأطراف الخارجية", "vendor staff with access to bank systems complete a short awareness course before access is given", ["Third party awareness course completion list", "Access request form with awareness check"]),
"3.1.6.2 c": ("Awareness for customers", "توعية العملاء", "customers receive awareness through SMS, the mobile app and the bank website", ["Customer awareness SMS campaign log, 2026", "Security tips page on the bank website"]),
"3.1.6.3": ("Tailored to groups and channels", "مخصص للفئات والقنوات", "content is tailored for executives, branches, IT and customers, and delivered by email, screens, workshops and the app", ["Awareness target group and channel matrix", "Executive briefing slides and branch workshop records"]),
"3.1.6.4": ("Activities all year", "أنشطة على مدار السنة", "awareness activities run every month according to the annual calendar", ["Awareness calendar 2026", "Delivered activities log by month"]),
"3.1.6.5 a": ("Explains security measures", "شرح الإجراءات الأمنية", "the content explains MFA, email filtering and how to report incidents", ["E-learning module 2: security measures", "Intranet page on reporting incidents"]),
"3.1.6.5 b": ("Explains roles and responsibilities", "شرح الأدوار والمسؤوليات", "the course covers what each staff member is responsible for under the policy", ["E-learning module 1: your responsibilities", "Course quiz results"]),
"3.1.6.5 c": ("Covers current threats", "يغطي التهديدات الحالية", "alerts on spear-phishing, whaling and fake invoices are shared when new threats appear", ["Threat alert emails to staff, 2026", "Whaling briefing for executives, May 2026"]),
"3.1.6.6 a": ("Measures effectiveness", "قياس الفعالية", "effectiveness is measured with phishing simulations and quiz scores", ["Phishing simulation results, 3 rounds in 2026 (click rate 11% to 5%)", "Course quiz score trend"]),
"3.1.6.6 b": ("Recommends improvements", "توصيات للتحسين", "the yearly evaluation produced recommendations that were added to the 2027 plan", ["Awareness program evaluation report 2026", "Draft awareness program 2027 with the changes"]),
"3.1.6.7": ("Customer security tips", "نصائح أمنية للعملاء", "retail and corporate customers get a list of security measures they can apply, such as OTP protection and device locks", ["Customer security guide for retail and corporate customers", "Corporate banking onboarding pack with security tips"]),
})
# 3.1.7 Training
C.update({
"3.1.7.1 a": ("Training for key roles", "تدريب الأدوار الرئيسية", "board members and executives attended a cyber security briefing in 2026", ["Board cyber security workshop attendance, Apr 2026", "Executive training records"]),
"3.1.7.1 b": ("Training for the cyber security team", "تدريب فريق الأمن السيبراني", "each cyber security staff member completed at least 40 hours of technical training", ["Cyber security team training hours report, 2026", "Certificates obtained in 2026"]),
"3.1.7.1 c": ("Training for IT and developers", "تدريب التقنية والمطورين", "developers and IT operators completed secure coding and secure operations courses", ["Secure coding course completion list", "IT operations security training records"]),
"3.1.7.1 d": ("Training for risk assessors", "تدريب مقيّمي المخاطر", "staff who do risk assessments were trained on the cyber risk methodology", ["Risk methodology training attendance, Feb 2026", "Training material and assessment results"]),
"3.1.7.2": ("Education to operate assets securely", "تعليم لتشغيل الأصول بأمان", "staff who run critical systems get annual education on secure operation of those systems", ["Annual education plan for system operators", "Completion records for critical system operators"]),
})
# 3.2.1 Risk management
C.update({
"3.2.1.1": ("Risk process defined and applied", "عملية مخاطر معرّفة ومطبقة", "the cyber risk methodology v3.0 was approved by the risk committee and used for all 2026 assessments", ["Cyber Security Risk Management Methodology v3.0 (approval, Jan 2026)", "Cyber risk register, Sep 2026"]),
"3.2.1.2": ("Focus on confidentiality, integrity and availability", "التركيز على السرية والسلامة والتوافر", "each risk is rated for its impact on confidentiality, integrity and availability", ["Methodology section 4: CIA impact scales", "Risk register columns for C, I and A ratings"]),
"3.2.1.3": ("Aligned with enterprise risk", "متوافقة مع إدارة المخاطر المؤسسية", "the cyber risk scales use the enterprise risk matrix, and top cyber risks feed the enterprise register", ["Enterprise Risk Management Framework, section 8 on cyber risk", "Enterprise risk register showing 9 cyber risks"]),
"3.2.1.4 a": ("Process covers identification", "العملية تغطي تحديد المخاطر", "the methodology sets how risks are identified through workshops, threat lists and audit findings", ["Methodology section 5: risk identification", "Risk identification workshop records, 2026"]),
"3.2.1.4 b": ("Process covers analysis", "العملية تغطي تحليل المخاطر", "the methodology sets how likelihood and impact are scored on a 5 by 5 matrix", ["Methodology section 6: risk analysis", "Completed risk analysis sheets"]),
"3.2.1.4 c": ("Process covers response", "العملية تغطي معالجة المخاطر", "the methodology sets the four treatment options and who approves each", ["Methodology section 7: risk response", "Approved treatment decisions, 2026"]),
"3.2.1.4 d": ("Process covers monitoring", "العملية تغطي المتابعة", "the methodology sets quarterly risk reviews and reporting to the committee", ["Methodology section 8: monitoring and review", "Quarterly risk review report, Q3 2026"]),
"3.2.1.5 a": ("Covers business processes", "تشمل العمليات التشغيلية", "risk assessments in 2026 covered 18 critical business processes", ["Business process risk assessments, 2026", "Process list linked to the business impact analysis"]),
"3.2.1.5 b": ("Covers business applications", "تشمل التطبيقات", "risk assessments covered 46 business applications ranked as critical or high", ["Application risk assessments, 2026", "Application inventory with risk ratings"]),
"3.2.1.5 c": ("Covers infrastructure", "تشمل البنية التحتية", "risk assessments covered data centers, networks, servers and cloud components", ["Infrastructure risk assessment report, 2026", "Infrastructure asset list with risk ratings"]),
"3.2.1.6 a": ("Risk check at project start", "تقييم المخاطر في بداية المشاريع", "every new project gets a security risk assessment at the initiation gate", ["Project initiation gate checklist with risk assessment", "Project risk assessments, 2026"]),
"3.2.1.6 b": ("Risk check before critical change", "تقييم المخاطر قبل التغيير الحرج", "critical changes need a risk assessment before the change board approves them", ["Change procedure section 4: risk assessment for critical changes", "Sample of 10 critical change tickets with assessments"]),
"3.2.1.6 c": ("Risk check before outsourcing", "تقييم المخاطر قبل الإسناد", "an outsourcing risk assessment is done before any outsourcing decision", ["Outsourcing risk assessments for 3 services in 2026", "Outsourcing committee minutes"]),
"3.2.1.6 d": ("Risk check for new products", "تقييم المخاطر للمنتجات الجديدة", "new products and technologies pass a security risk review in the product approval process", ["New product approval form with security sign-off", "Risk review of the new instant payments feature"]),
"3.2.1.7": ("Periodic assessment of existing assets", "تقييم دوري للأصول الحالية", "critical assets are assessed every year and others every two years, based on classification", ["Risk assessment schedule by asset class", "2026 assessment completion report (64 of 64 critical assets)"]),
"3.2.1.8 a": ("Business owners involved", "مشاركة ملاك الأعمال", "business owners attend the risk workshops for their processes and sign the results", ["Workshop attendance sheets with business owners", "Signed risk assessment results"]),
"3.2.1.8 b": ("IT specialists involved", "مشاركة مختصي التقنية", "IT specialists join the assessments of the systems they run", ["Workshop attendance sheets with IT staff", "Technical input notes in assessment files"]),
"3.2.1.8 c": ("Cyber security specialists involved", "مشاركة مختصي الأمن السيبراني", "a cyber security analyst leads each assessment", ["Assessment files naming the lead analyst", "Cyber security team assignment list"]),
"3.2.1.8 d": ("Key users involved", "مشاركة ممثلي المستخدمين", "key user representatives give input on how the systems are used", ["Workshop attendance sheets with key users", "User input sections in assessment files"]),
"3.2.1.9": ("Results reported to risk owner", "رفع النتائج لمالك الخطر", "each assessment report is sent to the risk owner with the risks and proposed treatment", ["Assessment report emails to risk owners", "Risk owner list in the register"]),
"3.2.1.10": ("Risk owner accepts results", "مالك الخطر يعتمد النتائج", "risk owners sign the assessment results in the GRC system", ["GRC system sign-off records for 2026 assessments", "Sample of signed assessment reports"]),
"3.2.1.11": ("Risk appetite and tolerance approved", "اعتماد الرغبة والتحمل للمخاطر", "the board approved the cyber risk appetite and tolerance limits for 2026", ["Cyber risk appetite statement 2026 (Board approval)", "Tolerance limits table by risk category"]),
"3.2.1.1.1": ("Risk identification done", "تنفيذ تحديد المخاطر", "112 risks were identified in 2026 from workshops, threat intelligence and audit findings", ["Risk identification log, 2026", "Cyber risk register (112 risks)"]),
"3.2.1.1.2": ("Central risk register", "سجل مخاطر مركزي", "all cyber risks are kept in one register in the GRC system", ["GRC system cyber risk register export, Sep 2026", "Register access and ownership settings"]),
"3.2.1.1.3": ("Covers assets, threats, weaknesses and controls", "تغطي الأصول والتهديدات والثغرات والضوابط", "each register entry names the asset, threat, vulnerability and the existing controls", ["Risk register field definitions", "Sample of 10 complete risk entries"]),
"3.2.1.2.1": ("Risk analysis done", "تنفيذ تحليل المخاطر", "every identified risk was scored for likelihood and impact", ["Risk analysis sheets, 2026", "Risk heat map, Q3 2026"]),
"3.2.1.2.2": ("Impact and likelihood rated", "تقدير الأثر والاحتمالية", "impact uses business scales (financial, customer, regulatory) and likelihood uses threat data", ["Methodology impact and likelihood scales", "Risk analysis with business impact ratings"]),
"3.2.1.3.1": ("Treated per risk appetite", "المعالجة حسب الرغبة في المخاطر", "all risks above appetite have an approved treatment plan", ["Risks above appetite report, Q3 2026", "Treatment plans linked to each risk"]),
"3.2.1.3.2": ("Treatment options documented", "توثيق خيارات المعالجة", "the chosen option (accept, avoid, transfer or mitigate) is recorded for each risk", ["Risk register treatment option column", "Methodology section 7.1: treatment options"]),
"3.2.1.3.3 a": ("Acceptance within set limits", "القبول ضمن حدود محددة", "risks can be accepted only within the approved tolerance limits", ["Tolerance limits table", "Accepted risks list checked against limits"]),
"3.2.1.3.3 b": ("Acceptance signed by the owner", "القبول بتوقيع المالك", "accepted risks are signed by the business owner and reported to the committee", ["Signed risk acceptance forms, 2026", "Committee minutes noting accepted risks"]),
"3.2.1.3.4": ("Risk avoidance decisions", "قرارات تجنب المخاطر", "a business owner postponed the open banking pilot in 2026 because of an unacceptable risk", ["Decision memo postponing the open banking pilot", "Related risk entry marked as avoided"]),
"3.2.1.3.5 a": ("Risk sharing with providers", "مشاركة المخاطر مع مزودين", "some risks are shared with the cyber insurance provider and the managed SOC provider", ["Cyber insurance policy 2026", "Managed SOC contract with liability clauses"]),
"3.2.1.3.5 b": ("Provider accepts shared risk", "المزود يقبل المخاطر المشتركة", "the providers accepted the shared risks in signed agreements", ["Signed insurance schedule", "Signed SOC service agreement"]),
"3.2.1.3.5 c": ("Sharing actually in place", "تحقق المشاركة فعلياً", "the insurance cover is active and the SOC provider runs the agreed services", ["Insurance certificate valid to Dec 2026", "SOC monthly service report"]),
"3.2.1.3.6 a": ("Controls identified", "تحديد الضوابط", "candidate controls are listed for each risk being mitigated", ["Treatment plans with candidate controls", "Control library used for selection"]),
"3.2.1.3.6 b": ("Controls evaluated, including cost", "تقييم الضوابط وتكلفتها", "each option is compared on strength, weakness and cost before selection", ["Control evaluation sheets with cost estimates", "Committee approval of selected options"]),
"3.2.1.3.6 c": ("Controls selected", "اختيار الضوابط", "the selected controls are recorded in the treatment plan with owners", ["Approved treatment plans, 2026", "Control owners list"]),
"3.2.1.3.6 d": ("Residual risk signed off", "اعتماد المخاطر المتبقية", "residual risk after controls is documented and signed by the business owner", ["Residual risk sign-off forms", "Register entries showing residual ratings"]),
"3.2.1.3.7": ("Risk treatment plan", "خطة معالجة المخاطر", "all treatment actions are in one plan with owners and dates", ["Risk treatment plan 2026 (58 actions)", "Treatment plan status report, Q3 2026"]),
"3.2.1.4.1 a": ("Progress tracked", "متابعة التقدم", "treatment progress is tracked monthly and late actions are escalated", ["Monthly treatment progress report", "Escalation emails for late actions"]),
"3.2.1.4.1 b": ("Agreed controls implemented", "تطبيق الضوابط المتفق عليها", "completed actions are checked to confirm the control is in place", ["Closure evidence for completed actions", "Verification checklist signed by the cyber security team"]),
"3.2.1.4.2": ("New controls reviewed for effectiveness", "مراجعة فعالية الضوابط الجديدة", "new controls are tested three months after go-live", ["Control effectiveness test results, 2026", "Test schedule for newly implemented controls"]),
})
# 3.2.2 Regulatory compliance
C.update({
"3.2.2.1 a": ("Compliance checked periodically", "مراجعة الالتزام بشكل دوري", "compliance with SAMA, NCA and PDPL requirements is assessed twice a year", ["Regulatory compliance procedure v1.4", "Compliance assessment reports, Mar and Sep 2026"]),
"3.2.2.1 b": ("Relevant departments involved", "مشاركة الإدارات المعنية", "compliance, legal, cyber security and IT take part in each assessment", ["Assessment kick-off attendance", "Department input sheets"]),
"3.2.2.1 c": ("Leads to updates", "ينتج عنه تحديث", "new SAMA circulars led to updates of the policy and two standards in 2026", ["Regulatory change log, 2026", "Updated documents with change notes"]),
})
# 3.2.3 Industry standards
C.update({
"3.2.3.1 a": ("PCI DSS compliance", "الالتزام بمعيار PCI DSS", "the bank is PCI DSS certified for 2026 by a qualified assessor", ["PCI DSS Attestation of Compliance, 2026", "QSA report on compliance"]),
"3.2.3.1 b": ("EMV compliance", "الالتزام بمعيار EMV", "all issued cards and terminals are EMV certified", ["EMV certification letters from the card schemes", "Terminal and card inventory with EMV status"]),
"3.2.3.1 c": ("SWIFT CSP compliance", "الالتزام بإطار SWIFT", "the SWIFT self-attestation for 2026 was submitted with all mandatory controls met", ["SWIFT KYC-SA attestation, 2026", "Independent assessment report for SWIFT CSP"]),
})
# 3.2.4 Review
C.update({
"3.2.4.1": ("Periodic reviews of critical assets", "مراجعات دورية للأصول الحرجة", "critical assets are reviewed every year by the cyber security team or an external firm", ["Cyber security review plan 2026", "Review reports for critical assets"]),
"3.2.4.2": ("Annual penetration tests", "اختبارات اختراق سنوية", "all customer and internet facing services were penetration tested in 2026", ["Penetration test reports for internet banking, mobile app and website", "External testing firm engagement letter"]),
"3.2.4.3": ("Review details recorded", "توثيق تفاصيل المراجعة", "each review records the scope, results, issues and recommended actions", ["Review report template", "Completed review reports, 2026"]),
"3.2.4.4": ("Results reported to owners", "رفع النتائج للمالك", "review results are sent to the business owner with a due date for each action", ["Review results emails to owners", "Action tracker with owners and due dates"]),
"3.2.4.5 a": ("Follow-up: issues addressed", "متابعة: معالجة الملاحظات", "a follow-up review checks every issue is fixed", ["Follow-up review report, Sep 2026", "Issue closure evidence"]),
"3.2.4.5 b": ("Follow-up: critical risks treated", "متابعة: معالجة المخاطر الحرجة", "critical findings are retested to confirm the fix works", ["Retest reports for critical findings", "Critical findings closure log"]),
"3.2.4.5 c": ("Follow-up: actions managed", "متابعة: إدارة الإجراءات", "open actions are reviewed monthly until closed", ["Monthly open actions report", "Committee summary of open review actions"]),
})
# 3.2.5 Audit
C.update({
"3.2.5.1": ("Independent audits to standards", "تدقيق مستقل وفق المعايير", "internal audit audits cyber security independently, following IIA standards and the SAMA framework", ["Internal Audit Charter (Audit Committee approval)", "Cyber security audit report 2026 referencing SAMA CSF"]),
"3.2.5.2": ("Per audit manual and plan", "وفق دليل وخطة التدقيق", "the 2026 cyber security audit followed the audit manual and was in the approved plan", ["Internal audit manual v5", "Audit plan 2026 showing the cyber security audit"]),
})
# 3.3.1 HR
C.update({
"3.3.1.1": ("HR security requirements applied", "متطلبات أمنية في الموارد البشرية", "the HR Security Procedure v2.1 is approved and applied to hiring, moves and exits", ["HR Security Procedure v2.1 (approval, Feb 2026)", "HR process checklists with security steps"]),
"3.3.1.2": ("HR process effectiveness measured", "قياس فعالية إجراءات الموارد البشرية", "HR and cyber security review the process twice a year using access removal and screening figures", ["HR security review report, H1 2026", "Leaver access removal KPI trend"]),
"3.3.1.3 a": ("Security and NDA clauses in contracts", "بنود الأمن وعدم الإفصاح في العقود", "the employment contract has security and non-disclosure clauses that last after employment ends", ["Employment contract template, clauses 14 and 15", "Sample of 10 signed contracts"]),
"3.3.1.3 b": ("Awareness at start and during employment", "توعية عند التعيين وأثناء العمل", "new joiners take the awareness course in their first week and everyone repeats it yearly", ["Onboarding checklist with the awareness course", "Annual course completion report"]),
"3.3.1.3 c": ("Disciplinary actions defined", "تحديد الإجراءات التأديبية", "the HR disciplinary policy lists security violations and their penalties", ["Disciplinary Policy section 6: security violations", "Disciplinary cases log, 2026"]),
"3.3.1.3 d": ("Screening and background checks", "التحقق والفحص الأمني", "all new joiners pass background and reference checks before starting", ["Background check reports for 2026 joiners", "Screening checklist signed by HR"]),
"3.3.1.3 e": ("Exit: access removed and assets returned", "عند المغادرة: سحب الصلاحيات واسترجاع الأصول", "on exit, access is removed within 24 hours and badges, tokens and laptops are returned", ["Leaver checklists signed by HR and IT", "Access removal report matched to HR exits"]),
})
# 3.3.2 Physical security
C.update({
"3.3.2.1": ("Physical security process applied", "إجراءات الأمن المادي مطبقة", "the Physical Security Standard v1.4 is approved and applied in data centers, head office and branches", ["Physical Security Standard v1.4", "Physical security inspection reports, 2026"]),
"3.3.2.2": ("Physical security effectiveness measured", "قياس فعالية الأمن المادي", "security tracks access incidents and inspection results every quarter", ["Quarterly physical security report", "Inspection findings tracker"]),
"3.3.2.3 a": ("Entry controls and visitors", "ضوابط الدخول والزوار", "badge access controls all entries and visitors are registered and escorted", ["Access control system configuration report", "Visitor log samples, Q3 2026"]),
"3.3.2.3 b": ("Monitoring and CCTV", "المراقبة والكاميرات", "CCTV covers entrances, data centers and ATMs, with 90 days of recordings kept", ["CCTV coverage map", "Recording retention settings screenshot"]),
"3.3.2.3 c": ("Data center protection", "حماية مراكز البيانات", "data center access needs badge and fingerprint, and the access list is reviewed every quarter", ["Data center access list review, Q3 2026", "Two-factor entry system logs"]),
"3.3.2.3 d": ("Environmental protection", "الحماية البيئية", "data centers have fire suppression, cooling and power backup that are tested", ["Fire suppression test certificate, 2026", "UPS and generator test reports"]),
"3.3.2.3 e": ("Assets protected through their lifecycle", "حماية الأصول طوال دورة حياتها", "devices are tracked when moved and are wiped before disposal", ["Asset transport forms", "Disposal certificates from the approved vendor"]),
})
# 3.3.3 Asset management
C.update({
"3.3.3.1": ("Asset management process applied", "إجراءات إدارة الأصول مطبقة", "the Asset Management Procedure is approved and the CMDB is the single source of assets", ["Asset Management Procedure v2.0", "CMDB export (4,820 assets), Sep 2026"]),
"3.3.3.2": ("Asset process effectiveness measured", "قياس فعالية إدارة الأصول", "asset accuracy is checked every quarter by comparing the CMDB with network scans", ["Quarterly asset reconciliation report", "Asset accuracy KPI trend (97%)"]),
"3.3.3.3 a": ("Unified asset register", "سجل أصول موحد", "all hardware, software and information assets are in one CMDB", ["CMDB asset classes list", "CMDB export"]),
"3.3.3.3 b": ("Owners and custodians", "الملاك والأمناء", "every asset has a named owner and custodian in the CMDB", ["CMDB report: assets with owner and custodian (99%)", "Owner acceptance emails"]),
"3.3.3.3 c": ("Linked to related processes", "الربط بالإجراءات ذات العلاقة", "the procedure links to change, disposal, risk and incident processes", ["Asset Management Procedure section 9: related processes", "Process map"]),
"3.3.3.3 d": ("Classification, labeling and handling", "التصنيف والتوسيم والتعامل", "assets are classified in four levels and labeled, with handling rules for each level", ["Information Classification Standard v1.3", "Classification field in the CMDB and document labels"]),
"3.3.3.3 e": ("Discovery of new assets", "اكتشاف الأصول الجديدة", "a network discovery tool finds new devices every week and adds them for review", ["Weekly discovery tool report", "New asset review tickets"]),
})
# 3.3.4 Architecture
C.update({
"3.3.4.1": ("Security architecture approved", "بنية أمنية معتمدة", "the Cyber Security Architecture v2.0 is approved and used for all new systems", ["Cyber Security Architecture v2.0 (committee approval)", "Architecture review board minutes, 2026"]),
"3.3.4.2": ("Architecture compliance monitored", "متابعة الالتزام بالبنية", "the architecture board checks new designs and tracks exceptions", ["Architecture compliance review log", "Architecture exceptions register"]),
"3.3.4.3 a": ("Capabilities based on business needs", "قدرات مبنية على احتياج الأعمال", "the architecture lists security capabilities and links each to a business need", ["Architecture section 2: capability map", "Business requirements traceability table"]),
"3.3.4.3 b": ("Architecture formally approved", "اعتماد البنية رسمياً", "the committee approved the architecture in April 2026", ["Committee minutes 2/2026 approving the architecture", "Signed architecture document"]),
"3.3.4.3 c": ("Qualified security architects", "مهندسو أمن مؤهلون", "two security architects with relevant certifications lead the design work", ["Security architect job descriptions", "Architect certifications (CISSP-ISSAP, TOGAF)"]),
"3.3.4.3 d": ("Security by design principles", "مبادئ الأمن من التصميم", "design principles such as least privilege and defense in depth are applied to every design", ["Architecture section 4: design principles", "Design review checklists for new systems"]),
"3.3.4.3 e": ("Periodic architecture review", "مراجعة دورية للبنية", "the architecture is reviewed every year and was updated in 2026", ["Architecture review report, 2026", "Version history of the architecture document"]),
})
# 3.3.5 IAM
C.update({
"3.3.5.1": ("IAM policy approved and applied", "سياسة الهويات والصلاحيات معتمدة", "the IAM Policy v3.2 sets roles and duties and is applied through the IAM system", ["Identity and Access Management Policy v3.2", "IAM system configuration report"]),
"3.3.5.2": ("IAM compliance monitored", "متابعة الالتزام بسياسة الصلاحيات", "access reviews and policy checks are done every quarter", ["Quarterly access review completion report", "IAM compliance exceptions list"]),
"3.3.5.3": ("IAM controls effectiveness measured", "قياس فعالية ضوابط الصلاحيات", "orphan accounts, MFA coverage and review completion are measured each quarter", ["IAM KPI report, Q3 2026", "Orphan account trend"]),
"3.3.5.4 a": ("Need to know and need to have", "الحاجة للمعرفة والحاجة للاستخدام", "access is given by role, based on need to know and need to have", ["Role-based access matrix for core banking", "Access request forms with business justification"]),
"3.3.5.4 b": ("Joiners, movers and leavers", "إدارة المنضمين والمنتقلين والمغادرين", "access for staff, contractors and vendors is managed through joiner, mover and leaver flows", ["Joiner, mover and leaver procedure", "Sample of 20 completed access tickets"]),
"3.3.5.4 c": ("Automated access management", "أتمتة إدارة الصلاحيات", "the IAM system creates and removes accounts automatically from the HR system", ["IAM and HR integration design", "Automation run logs"]),
"3.3.5.4 d": ("Central IAM function", "مركزية إدارة الصلاحيات", "one IAM team manages access for all systems", ["IAM team mandate", "List of systems connected to central IAM"]),
"3.3.5.4 e": ("MFA for critical systems", "التحقق متعدد العوامل للأنظمة الحرجة", "MFA is enforced for remote access, admin accounts and critical systems", ["MFA coverage report (100% of admin and remote access)", "MFA configuration screenshots"]),
"3.3.5.4 f": ("Privileged and remote access", "الصلاحيات المميزة والوصول عن بعد", "privileged accounts are kept in the PAM vault and sessions are recorded", ["PAM vault account report", "Session recording review records"]),
})
# 3.3.6 Application security
C.update({
"3.3.6.1": ("Application security standards applied", "معايير أمن التطبيقات مطبقة", "the Secure Software Development Standard v2.0 is approved and applied to all in-house and vendor apps", ["Secure Software Development Standard v2.0", "Application security review records"]),
"3.3.6.2": ("Application standard compliance monitored", "متابعة الالتزام بمعايير التطبيقات", "releases are checked against the standard before go-live", ["Release security checklists", "Exceptions register"]),
"3.3.6.3": ("Application controls effectiveness measured", "قياس فعالية ضوابط التطبيقات", "the share of releases with no critical findings is measured each quarter", ["Application security KPI report, Q3 2026", "Findings trend by release"]),
"3.3.6.4": ("Secure SDLC followed", "اتباع دورة تطوير آمنة", "development follows the secure SDLC with threat modeling, code scans and testing", ["Secure SDLC procedure", "SDLC records for release 2026.3"]),
"3.3.6.5 a": ("Secure coding standards", "معايير البرمجة الآمنة", "developers follow the secure coding standard based on OWASP", ["Secure Coding Standard v1.2", "Code review checklist"]),
"3.3.6.5 b": ("Security controls in applications", "الضوابط الأمنية في التطبيقات", "application settings, logging and authentication follow the standard baseline", ["Application security baseline", "Configuration review reports"]),
"3.3.6.5 c": ("Segregation of duties", "فصل المهام", "each critical application has an authorization matrix that separates conflicting duties", ["Authorization matrices for core banking and payments", "Segregation of duties conflict report"]),
"3.3.6.5 d": ("Data protected by classification", "حماية البيانات حسب التصنيف", "customer data is encrypted and masked based on its classification", ["Data protection design for customer data", "Masking configuration in test environments"]),
"3.3.6.5 e": ("Application vulnerability and patching", "ثغرات وتحديثات التطبيقات", "applications are scanned and patched within the set time limits", ["Application scan reports", "Patch records for application components"]),
"3.3.6.5 f": ("Application backup and recovery", "النسخ الاحتياطي والاستعادة للتطبيقات", "application data is backed up daily and restore is tested every quarter", ["Backup job reports", "Restore test results, Q3 2026"]),
"3.3.6.5 g": ("Periodic compliance review", "مراجعة التزام دورية", "critical applications get a yearly security compliance review", ["Application compliance review reports, 2026", "Review schedule"]),
})
# 3.3.7 Change management
C.update({
"3.3.7.1": ("Change process approved and applied", "إجراءات التغيير معتمدة ومطبقة", "the Change Management Procedure v4.0 is approved and all changes go through the ITSM tool", ["Change Management Procedure v4.0", "ITSM change records, 2026"]),
"3.3.7.2": ("Change compliance monitored", "متابعة الالتزام بإجراءات التغيير", "unauthorized changes are detected by comparing changes in systems with approved tickets", ["Monthly unauthorized change report", "Change compliance review"]),
"3.3.7.3": ("Change controls effectiveness measured", "قياس فعالية ضوابط التغيير", "failed and emergency changes are measured each quarter", ["Change KPI report, Q3 2026", "Failed change trend"]),
"3.3.7.4 a": ("Security impact of changes", "تقييم الأثر الأمني للتغييرات", "every change is classified and its security impact is assessed in the ticket", ["Change ticket template with security impact", "Sample of 20 change tickets"]),
"3.3.7.4 b": ("Security testing of changes", "الاختبار الأمني للتغييرات", "major changes get penetration tests or code reviews before release", ["Security test reports for major changes", "Code review records"]),
"3.3.7.4 c": ("Business owner approval", "موافقة مالك الأعمال", "the business owner approves each change in the ITSM tool", ["ITSM approval history", "Sample of approved changes"]),
"3.3.7.4 d": ("Cyber security approval before CAB", "موافقة الأمن السيبراني قبل اللجنة", "cyber security approves changes before they reach the change board", ["ITSM workflow showing the security step", "Security approvals log"]),
"3.3.7.4 e": ("CAB approval", "موافقة لجنة التغيير", "the Change Advisory Board approves changes every week", ["CAB minutes, 2026", "CAB approval records"]),
"3.3.7.4 f": ("Post-implementation review", "مراجعة ما بعد التنفيذ", "major changes get a review of security controls after go-live", ["Post-implementation review reports", "Review checklist"]),
"3.3.7.4 g": ("Separate dev, test and production", "فصل بيئات التطوير والاختبار والإنتاج", "development, testing and production are separate, and developers have no production access", ["Environment design diagram", "Access report showing no developer production access"]),
"3.3.7.4 h": ("Emergency change procedure", "إجراءات التغيير الطارئ", "emergency changes follow a fast-track procedure and are reviewed within 48 hours", ["Emergency change procedure", "Emergency change review records"]),
"3.3.7.4 i": ("Rollback plans", "خطط التراجع", "each change ticket includes a tested rollback plan", ["Change template rollback section", "Sample of rollback plans"]),
})
# 3.3.8 Infrastructure
C.update({
"3.3.8.1": ("Infrastructure standards approved", "معايير أمن البنية التحتية معتمدة", "the Infrastructure Security Standard and CIS-based hardening baselines are approved and applied", ["Infrastructure Security Standard v2.0", "Hardening baselines for Windows, Linux and network devices"]),
"3.3.8.2": ("Infrastructure compliance monitored", "متابعة الالتزام بمعايير البنية", "a compliance scanner checks systems against the baselines every month", ["Monthly hardening compliance report", "Non-compliance tickets"]),
"3.3.8.3": ("Infrastructure controls effectiveness measured", "قياس فعالية ضوابط البنية", "baseline compliance and patch levels are measured each quarter", ["Infrastructure KPI report, Q3 2026", "Compliance trend by platform"]),
"3.3.8.4": ("Covers data centers, DR and offices", "تشمل مراكز البيانات والتعافي والمكاتب", "the standard applies to the main data center, the DR site and all offices", ["Standard section 1.3: scope", "Compliance scan coverage by site"]),
"3.3.8.5": ("Covers all infrastructure types", "تشمل كل أنواع البنية التحتية", "the standard covers servers, virtual machines, firewalls, network devices, IDS and IPS, and wireless", ["Standard annex A: covered technologies", "Baseline list by technology"]),
"3.3.8.6 a": ("Security settings and logging", "الإعدادات الأمنية والسجلات", "systems use approved settings and send their logs to the SIEM", ["Configuration baseline documents", "SIEM log source list"]),
"3.3.8.6 b": ("Segregation of duties in infrastructure", "فصل المهام في البنية التحتية", "admin roles are split between system, network and security teams", ["Infrastructure authorization matrix", "Admin group membership report"]),
"3.3.8.6 c": ("Data protected by classification", "حماية البيانات حسب التصنيف", "storage holding confidential data is encrypted", ["Storage encryption report", "Data classification mapping to systems"]),
"3.3.8.6 d": ("Approved software and secure protocols", "برامج معتمدة وبروتوكولات آمنة", "only approved software is installed and insecure protocols such as Telnet and SMBv1 are disabled", ["Approved software list", "Protocol scan report"]),
"3.3.8.6 e": ("Network segmentation", "تقسيم الشبكات", "the network is split into zones with firewalls between them", ["Network segmentation diagram", "Firewall rule review, Q3 2026"]),
"3.3.8.6 f": ("Malware and APT protection", "الحماية من البرمجيات الخبيثة", "EDR runs on all servers and endpoints, with application whitelisting on critical servers", ["EDR coverage report (99%)", "Whitelisting policy for critical servers"]),
"3.3.8.6 g": ("Infrastructure patching", "تحديثات البنية التحتية", "patches are applied monthly and critical ones within 15 days", ["Monthly patch compliance report", "Patch exceptions register"]),
"3.3.8.6 h": ("DDoS protection", "الحماية من هجمات حجب الخدمة", "a scrubbing service with agreed bandwidth protects internet services with 24x7 monitoring", ["DDoS service contract with bandwidth terms", "DDoS test report, 2026"]),
"3.3.8.6 i": ("Infrastructure backup and recovery", "النسخ الاحتياطي والاستعادة للبنية", "backups run daily and recovery is tested in the DR site every year", ["Backup reports", "DR test report, Jun 2026"]),
"3.3.8.6 j": ("Periodic compliance review", "مراجعة التزام دورية", "infrastructure gets a yearly compliance review by the cyber security team", ["Infrastructure compliance review report, 2026", "Review findings tracker"]),
})
# 3.3.9 Cryptography
C.update({
"3.3.9.1": ("Cryptography standard approved", "معيار التشفير معتمد", "the Cryptography Standard v1.5 is approved and applied", ["Cryptography Standard v1.5", "Approval record"]),
"3.3.9.2": ("Cryptography compliance monitored", "متابعة الالتزام بمعيار التشفير", "a TLS and certificate scan checks systems every month", ["Monthly TLS and certificate scan report", "Weak cipher remediation tickets"]),
"3.3.9.3": ("Cryptography effectiveness measured", "قياس فعالية التشفير", "key rotation and certificate expiry are measured each quarter", ["Cryptography KPI report, Q3 2026", "Certificate expiry trend"]),
"3.3.9.4 a": ("Approved cryptographic solutions", "حلول التشفير المعتمدة", "the standard lists approved algorithms and key lengths, such as AES-256 and RSA-3072", ["Standard section 3: approved algorithms", "Restrictions table"]),
"3.3.9.4 b": ("When encryption must be used", "متى يجب استخدام التشفير", "the standard says when encryption is required, for example data in transit and confidential data at rest", ["Standard section 4: use cases", "Mapping of systems to encryption use cases"]),
"3.3.9.4 c": ("Key management", "إدارة المفاتيح", "keys are kept in HSMs with lifecycle, archiving and recovery procedures", ["Key management procedure", "HSM key inventory and rotation log"]),
})
# 3.3.10 BYOD
C.update({
"3.3.10.1": ("BYOD standard approved", "معيار الأجهزة الشخصية معتمد", "the BYOD Policy and MDM standard are approved and applied", ["BYOD Policy v1.1", "MDM Standard v1.0"]),
"3.3.10.2": ("BYOD compliance monitored", "متابعة الالتزام بمعيار الأجهزة الشخصية", "the MDM tool reports non-compliant devices every week", ["Weekly MDM compliance report", "Blocked device tickets"]),
"3.3.10.3": ("BYOD controls effectiveness measured", "قياس فعالية ضوابط الأجهزة الشخصية", "device compliance and lost device cases are measured each quarter", ["BYOD KPI report, Q3 2026", "Lost device incident log"]),
"3.3.10.4 a": ("User responsibilities and training", "مسؤوليات المستخدم وتدريبه", "users sign the BYOD agreement and complete a short course before enrolling", ["Signed BYOD user agreements", "BYOD course completion list"]),
"3.3.10.4 b": ("Restrictions explained to staff", "توضيح القيود للموظفين", "the agreement explains remote wipe and monitoring of the work container", ["BYOD agreement section 4: restrictions", "BYOD FAQ on the intranet"]),
"3.3.10.4 c": ("Work data kept separate", "فصل بيانات العمل عن الشخصية", "work email and files sit in an encrypted container separate from personal data", ["MDM container configuration", "Container policy screenshots"]),
"3.3.10.4 d": ("Approved apps only", "تطبيقات معتمدة فقط", "only apps on the approved list can access work data", ["Approved mobile app list", "MDM app policy"]),
"3.3.10.4 e": ("MDM with access control and encryption", "إدارة الأجهزة مع التحكم والتشفير", "MDM enforces a PIN, encryption and remote wipe on 1,240 enrolled devices", ["MDM enrollment report (1,240 devices)", "MDM security policy settings"]),
})
# 3.3.11 Secure disposal
C.update({
"3.3.11.1": ("Disposal procedure approved", "إجراءات الإتلاف الآمن معتمدة", "the Secure Disposal Procedure v1.1 is approved and applied", ["Secure Disposal Procedure v1.1", "Disposal requests log, 2026"]),
"3.3.11.2": ("Disposal compliance monitored", "متابعة الالتزام بالإتلاف", "each disposal is checked against its certificate by IT asset management", ["Disposal reconciliation report", "Certificates matched to the CMDB"]),
"3.3.11.3": ("Disposal effectiveness measured", "قياس فعالية الإتلاف", "the share of disposals with full records is measured each quarter", ["Disposal KPI report, Q3 2026", "Sample verification of wiped drives"]),
"3.3.11.4": ("Disposal per legal requirements", "الإتلاف وفق المتطلبات النظامية", "records are disposed only after the retention period in the retention schedule ends", ["Records Retention Schedule", "Legal approval of the disposal batch"]),
"3.3.11.5": ("Information made non-retrievable", "جعل المعلومات غير قابلة للاسترجاع", "drives are wiped to NIST 800-88 and paper is crosscut shredded", ["Wiping software reports", "Shredding certificates"]),
"3.3.11.6": ("Disposal vendors comply", "التزام مزودي الإتلاف", "the disposal vendor contract requires the bank standard and the vendor is audited yearly", ["Disposal vendor contract", "Vendor audit report, 2026"]),
})
# 3.3.12 Payment systems
C.update({
"3.3.12.1": ("SARIE security policy", "سياسة أمن نظام سريع", "SARIE systems follow the SARIE Information Security Policy and were assessed in 2026", ["SARIE compliance assessment report, 2026", "SARIE system hardening records"]),
"3.3.12.2": ("mada security rules", "قواعد أمن مدى", "mada systems follow the mada security framework and the bank passed the 2026 review", ["mada compliance review letter, 2026", "mada security controls checklist"]),
})
# 3.3.13 Electronic banking
C.update({
"3.3.13.1": ("E-banking standards approved", "معايير الخدمات الإلكترونية معتمدة", "the Electronic Banking Security Standard is approved and applied to online, mobile, ATM and SMS services", ["Electronic Banking Security Standard v1.3", "Approval record"]),
"3.3.13.2": ("E-banking compliance monitored", "متابعة الالتزام بالمعايير الإلكترونية", "e-banking services are checked against the standard before each release and every quarter", ["Quarterly e-banking compliance report", "Release security checklists"]),
"3.3.13.3": ("E-banking controls effectiveness measured", "قياس فعالية ضوابط الخدمات الإلكترونية", "fraud cases and account takeovers are measured each month", ["E-banking fraud KPI report", "Account takeover trend, 2026"]),
"3.3.13.4 a": ("Brand protection", "حماية العلامة التجارية", "a brand protection service takes down fake sites and fake social media accounts", ["Brand protection service reports (37 takedowns in 2026)", "Service contract"]),
"3.3.13.4 b": ("Online and mobile banking security", "أمن الخدمات المصرفية عبر الإنترنت والجوال", "the app is only in official stores and uses device binding, OTP and session timeouts", ["Mobile app security design", "Mobile app penetration test report, 2026"]),
"3.3.13.4 c": ("ATM and POS security", "أمن أجهزة الصراف ونقاط البيع", "ATMs have anti-skimming, hardened software and are monitored for tampering", ["ATM security standard and hardening baseline", "ATM tamper alerts log"]),
"3.3.13.4 d": ("SMS notifications without sensitive data", "رسائل نصية بدون بيانات حساسة", "SMS alerts do not show balances or full account numbers", ["SMS template review", "Sample SMS messages"]),
})
# 3.3.14 Event management
C.update({
"3.3.14.1": ("Event management process approved", "إجراءات إدارة الأحداث معتمدة", "the Security Event Management Procedure v2.0 is approved and run by the SOC", ["Security Event Management Procedure v2.0", "SOC operating model"]),
"3.3.14.2": ("Event controls effectiveness measured", "قياس فعالية ضوابط الأحداث", "detection time and alert handling are measured monthly and trended", ["SOC KPI and KRI dashboard, Q1 to Q3 2026", "Monthly SOC report"]),
"3.3.14.3 a": ("Monitoring standard for all assets", "معيار مراقبة لكل الأصول", "the monitoring standard sets which events each asset type must log", ["Security Monitoring Standard v1.2", "Log source coverage report (96%)"]),
"3.3.14.4 a": ("Dedicated SOC team", "فريق مركز عمليات أمنية", "a SOC team of 12 analysts runs monitoring", ["SOC team structure", "SOC roster"]),
"3.3.14.4 b": ("Trained SOC staff", "فريق مدرب", "SOC analysts get yearly training and certifications", ["SOC training records", "Analyst certifications"]),
"3.3.14.4 c": ("Restricted SOC area", "منطقة مقيدة للمركز", "the SOC room has badge and fingerprint access", ["SOC access list", "Physical access logs"]),
"3.3.14.4 d": ("24x7 monitoring", "مراقبة على مدار الساعة", "the SOC works in shifts covering 24x7", ["SOC shift schedule", "Shift handover logs"]),
"3.3.14.4 e": ("Malware detection and handling", "كشف البرمجيات الخبيثة ومعالجتها", "EDR alerts go to the SOC and are handled with a playbook", ["Malware handling playbook", "Malware alert tickets"]),
"3.3.14.4 f": ("Suspicious event handling", "معالجة الأحداث المشبوهة", "suspicious events are triaged within 15 minutes for high alerts", ["Alert triage procedure", "Triage time report"]),
"3.3.14.4 g": ("Network packet analysis", "تحليل حزم الشبكة", "a network detection tool inspects traffic at the internet edge and the data center core", ["NDR deployment design", "NDR alert samples"]),
"3.3.14.4 h": ("Protected logs", "حماية السجلات", "logs are stored in write-once storage for 12 months", ["Log retention configuration", "Log integrity check report"]),
"3.3.14.4 i": ("Compliance monitoring of standards", "مراقبة الالتزام بالمعايير", "the SOC flags systems that drift from the hardening baselines", ["Configuration drift alerts", "Compliance monitoring report"]),
"3.3.14.4 j": ("Central log correlation (SIEM)", "تحليل مركزي للسجلات", "the SIEM correlates logs with 180 use cases", ["SIEM use-case library", "Use-case review minutes"]),
"3.3.14.4 k": ("Incident reporting from the SOC", "رفع الحوادث من المركز", "confirmed alerts are raised as incidents to the incident team", ["SOC to incident escalation procedure", "Escalated incident tickets"]),
"3.3.14.4 l": ("Independent SOC testing", "اختبار مستقل للمركز", "a red team exercise tested the SOC in 2026", ["Red team report, Aug 2026", "SOC improvement actions"]),
})
# 3.3.15 Incident management
C.update({
"3.3.15.1": ("Incident process aligned with enterprise", "إجراءات الحوادث متوافقة مع المؤسسة", "the Incident Response Plan v3.0 is approved and linked to the bank's crisis process", ["Cyber Security Incident Response Plan v3.0", "Enterprise incident and crisis procedure"]),
"3.3.15.2": ("Incident controls effectiveness measured", "قياس فعالية ضوابط الحوادث", "time to contain and time to close are measured and trended each quarter", ["Incident KPI and KRI report, Q3 2026", "Trend charts"]),
"3.3.15.3": ("Events that need a response", "الأحداث التي تتطلب استجابة", "the plan lists the mandatory and suspicious events that must be handled", ["Plan annex A: event categories", "Playbook index"]),
"3.3.15.4 a": ("Dedicated incident team", "فريق حوادث مخصص", "a CERT of 6 staff handles incidents", ["CERT team structure", "On-call roster"]),
"3.3.15.4 b": ("Trained incident staff", "فريق مدرب", "CERT staff are trained every year and join exercises", ["CERT training records", "Exercise attendance"]),
"3.3.15.4 c": ("Certified forensic capacity", "قدرة جنائية معتمدة", "two staff are certified in forensics and an external firm is on retainer", ["Forensic certifications (GCFA)", "Forensic retainer contract"]),
"3.3.15.4 d": ("Restricted CERT area", "منطقة مقيدة للفريق", "the CERT room has restricted access", ["CERT room access list", "Access logs"]),
"3.3.15.4 e": ("Incident classification", "تصنيف الحوادث", "incidents are classified as low, medium, high or critical", ["Plan section 5: classification matrix", "Incident register with classifications"]),
"3.3.15.4 f": ("Timely handling and tracking", "المعالجة في الوقت والمتابعة", "incidents are tracked in the ITSM tool against SLAs", ["Incident SLA report", "Incident tickets"]),
"3.3.15.4 g": ("Evidence protected", "حماية الأدلة", "evidence is collected with a chain of custody form", ["Chain of custody forms", "Evidence storage log"]),
"3.3.15.4 h": ("Forensics and root cause", "التحليل الجنائي والسبب الجذري", "high incidents get a root cause analysis report", ["Root cause reports, 2026", "Lessons learned register"]),
"3.3.15.4 i": ("Improvements reported", "رفع التحسينات", "lessons learned are reported to the CISO and the committee", ["Committee minutes with incident lessons", "Improvement action tracker"]),
"3.3.15.4 j": ("Incident repository", "سجل الحوادث", "all incidents are kept in one register", ["Incident register export, 2026", "Register retention settings"]),
"3.3.15.5": ("SAMA informed immediately", "إبلاغ ساما فوراً", "medium and high incidents were reported to SAMA IT Risk Supervision within the required time", ["SAMA notification emails, 2026", "Notification procedure"]),
"3.3.15.6": ("SAMA no objection before media", "عدم ممانعة ساما قبل الإعلام", "the communications procedure requires SAMA no objection before any media statement", ["Crisis communications procedure section 3", "No objection request for the March 2026 statement"]),
"3.3.15.7 a": ("Report: incident title", "التقرير: عنوان الحادثة", "the SAMA incident report template includes the title", ["SAMA incident report template", "Submitted incident report, Apr 2026"]),
"3.3.15.7 b": ("Report: classification", "التقرير: التصنيف", "the report states the classification and the reason", ["Report template section 2", "Submitted report"]),
"3.3.15.7 c": ("Report: date and time of occurrence", "التقرير: تاريخ ووقت الوقوع", "the report records when the incident happened", ["Report template section 3", "Incident timeline"]),
"3.3.15.7 d": ("Report: date and time of detection", "التقرير: تاريخ ووقت الاكتشاف", "the report records when the incident was detected", ["Report template section 3", "SIEM alert timestamp"]),
"3.3.15.7 e": ("Report: affected assets", "التقرير: الأصول المتأثرة", "the report lists the affected systems and data", ["Report template section 4", "Affected asset list"]),
"3.3.15.7 f": ("Report: technical details", "التقرير: التفاصيل الفنية", "the report includes the technical details of the attack", ["Report template section 5", "Technical analysis annex"]),
"3.3.15.7 g": ("Report: root cause", "التقرير: السبب الجذري", "the report includes the root cause analysis", ["Report template section 6", "Root cause report"]),
"3.3.15.7 h": ("Report: corrective actions", "التقرير: الإجراءات التصحيحية", "the report lists corrective actions with owners and dates", ["Report template section 7", "Corrective action plan"]),
"3.3.15.7 i": ("Report: impact description", "التقرير: وصف الأثر", "the report describes the impact on customers and services", ["Report template section 8", "Impact assessment"]),
"3.3.15.7 j": ("Report: total estimated loss", "التقرير: إجمالي الخسارة المقدرة", "the report gives the estimated financial loss", ["Report template section 9", "Finance loss estimate"]),
"3.3.15.7 k": ("Report: estimated cost of actions", "التقرير: تكلفة الإجراءات", "the report gives the estimated cost of the corrective actions", ["Report template section 10", "Cost estimate"]),
})
# 3.3.16 Threat management
C.update({
"3.3.16.1": ("Threat intelligence process approved", "إجراءات استخبارات التهديدات معتمدة", "the Threat Intelligence Procedure is approved and run by the SOC", ["Threat Intelligence Procedure v1.3", "Threat intelligence reports, 2026"]),
"3.3.16.2": ("Threat process effectiveness measured", "قياس فعالية إدارة التهديدات", "the share of threats acted on within SLA is measured and trended", ["Threat KPI and KRI report, Q3 2026", "Trend charts"]),
"3.3.16.3 a": ("Internal sources used", "استخدام مصادر داخلية", "SIEM, EDR, IDS and proxy logs feed threat analysis", ["Internal source list", "Threat hunting reports"]),
"3.3.16.3 b": ("Reliable external sources used", "استخدام مصادر خارجية موثوقة", "intelligence comes from SAMA, NCA, the banking CERT and a commercial feed", ["External source list", "Commercial feed subscription"]),
"3.3.16.3 c": ("Analysis methodology", "منهجية التحليل", "threats are analyzed every week with a defined method", ["Analysis method section of the procedure", "Weekly threat analysis notes"]),
"3.3.16.3 d": ("Threat details recorded", "توثيق تفاصيل التهديد", "reports record the actor, method, motive and target", ["Threat report template", "Sample threat reports"]),
"3.3.16.3 e": ("Actionable intelligence", "معلومات قابلة للتنفيذ", "each report states actions for the SOC, risk or IT teams", ["Action tracker for threat reports", "IOC blocks added to security tools"]),
"3.3.16.3 f": ("Intelligence shared", "مشاركة المعلومات", "relevant intelligence is shared with SAMA and the banking sector group", ["Sharing log with SAMA and sector peers", "Sector meeting attendance"]),
})
# 3.3.17 Vulnerability management
C.update({
"3.3.17.1": ("Vulnerability process approved", "إجراءات إدارة الثغرات معتمدة", "the Vulnerability Management Procedure v2.2 is approved and applied", ["Vulnerability Management Procedure v2.2", "Scan schedule 2026"]),
"3.3.17.2": ("Vulnerability process effectiveness measured", "قياس فعالية إدارة الثغرات", "fix time by severity is measured and trended every month", ["Vulnerability KPI and KRI dashboard, Q1 to Q3 2026", "Monthly vulnerability report"]),
"3.3.17.3 a": ("All assets in scope", "كل الأصول ضمن النطاق", "scans cover servers, endpoints, network devices, applications and cloud", ["Scan coverage report (98% of CMDB assets)", "Scanner asset groups"]),
"3.3.17.3 b": ("Risk-based scan frequency", "تكرار الفحص حسب المخاطر", "internet-facing systems are scanned weekly and internal systems monthly", ["Scan schedule by asset risk", "Scan job history"]),
"3.3.17.3 c": ("Vulnerabilities classified", "تصنيف الثغرات", "findings are rated critical, high, medium or low using CVSS and asset value", ["Classification table in the procedure", "Scan reports with ratings"]),
"3.3.17.3 d": ("Fix timelines per class", "مدد الإغلاق لكل تصنيف", "critical findings are fixed in 15 days, high in 30, medium in 90", ["Procedure section 6: remediation SLAs", "SLA compliance report"]),
"3.3.17.3 e": ("Priority for classified assets", "أولوية للأصول المصنفة", "findings on critical and confidential assets are fixed first", ["Prioritization rules", "Remediation queue sorted by asset class"]),
"3.3.17.3 f": ("Patch management", "إدارة التحديثات", "patches are tested and deployed monthly through the patch tool", ["Patch deployment reports", "Patch test records"]),
})
# 3.4.1 Contract and vendor management
C.update({
"3.4.1.1": ("Security in contracts and vendor process", "الأمن في العقود وإدارة الموردين", "the Third Party Security Procedure is approved and used in procurement", ["Third Party Cyber Security Procedure v1.4", "Procurement procedure with the security step"]),
"3.4.1.2": ("Vendor process compliance monitored", "متابعة الالتزام بإدارة الموردين", "procurement files are checked for the security step every quarter", ["Quarterly procurement compliance check", "Exceptions list"]),
"3.4.1.3": ("Vendor controls effectiveness measured", "قياس فعالية ضوابط الموردين", "the share of critical vendors assessed and their open findings are measured", ["Vendor risk KPI report, Q3 2026", "Vendor findings tracker"]),
"3.4.1.4 a": ("When cyber security must be involved", "متى يجب إشراك الأمن السيبراني", "cyber security must review any vendor that touches bank data or systems", ["Procedure section 3: involvement criteria", "Vendor intake form"]),
"3.4.1.4 b": ("Baseline security requirements", "المتطلبات الأمنية الأساسية", "a baseline security annex is attached to all contracts", ["Standard security annex", "Sample of contracts with the annex"]),
"3.4.1.4 c": ("Right to audit", "حق التدقيق", "contracts give the bank the right to review and audit vendor security", ["Right-to-audit clause", "Vendor audit performed in 2026"]),
"3.4.1.5 a": ("Risk assessment in procurement", "تقييم المخاطر في الشراء", "a vendor risk assessment is done before contract award", ["Vendor risk assessments for 2026 tenders", "Procurement approval forms"]),
"3.4.1.5 b": ("Security requirements in tenders", "المتطلبات الأمنية في المناقصات", "tenders include a security requirements section", ["Tender template security section", "Sample tender documents"]),
"3.4.1.5 c": ("Vendor replies evaluated", "تقييم ردود الموردين", "cyber security scores vendor replies on the security section", ["Security evaluation sheets", "Tender evaluation minutes"]),
"3.4.1.5 d": ("Agreed requirements tested", "اختبار المتطلبات المتفق عليها", "high-risk vendor solutions are tested before go-live", ["Vendor solution security test reports", "Go-live approvals"]),
"3.4.1.5 e": ("Incident escalation with vendors", "التصعيد مع الموردين عند الحوادث", "contracts set who to call and how fast the vendor must report incidents", ["Contract incident notification clause (24 hours)", "Vendor contact list"]),
"3.4.1.5 f": ("Security at exit or renewal", "الأمن عند الإنهاء أو التجديد", "contracts cover data return, deletion and access removal at exit", ["Exit clause in contracts", "Exit checklist for ended contracts"]),
"3.4.1.5 g": ("Mutual confidentiality agreement", "اتفاقية سرية متبادلة", "a signed NDA is required before sharing any information", ["NDA template", "Signed NDAs for 2026 vendors"]),
"3.4.1.6 a": ("Periodic vendor security reporting", "تقارير أمنية دورية من الموردين", "critical vendors report on security SLAs every quarter and are reviewed", ["Vendor quarterly security reports", "Vendor review meeting minutes"]),
})
# 3.4.2 Outsourcing
C.update({
"3.4.2.1": ("Security in the outsourcing policy", "الأمن في سياسة الإسناد", "the Outsourcing Policy includes cyber security requirements and was shared with business units", ["Outsourcing Policy v2.0", "Communication to business units"]),
"3.4.2.2": ("Outsourcing requirements measured", "قياس متطلبات الإسناد", "outsourced services are evaluated every year against the security requirements", ["Annual outsourcing security review", "Service scorecards"]),
"3.4.2.3 a": ("SAMA approval before material outsourcing", "موافقة ساما قبل الإسناد الجوهري", "SAMA approval was obtained before the 2026 managed SOC outsourcing", ["SAMA no objection letter for the managed SOC", "Outsourcing request submitted to SAMA"]),
"3.4.2.3 b": ("Cyber security involved", "إشراك الأمن السيبراني", "cyber security reviews every outsourcing case before approval", ["Outsourcing approval form with security sign-off", "Security review notes"]),
"3.4.2.3 c": ("Follows SAMA outsourcing rules", "الالتزام بتعليمات ساما للإسناد", "the policy follows the SAMA outsourcing rules and is checked by compliance", ["Compliance review of the outsourcing policy", "Mapping to the SAMA outsourcing rules"]),
})
# 3.4.3 Cloud
C.update({
"3.4.3.1": ("Cloud policy approved and shared", "سياسة الحوسبة السحابية معتمدة", "the Cloud Computing Policy and cloud security standard are approved and shared", ["Cloud Computing Policy v1.2", "Cloud Security Standard v1.0"]),
"3.4.3.2": ("Cloud policy compliance monitored", "متابعة الالتزام بسياسة السحابة", "a cloud posture tool checks cloud settings every day", ["CSPM daily findings report", "Remediation tickets"]),
"3.4.3.3": ("Cloud controls measured", "قياس ضوابط السحابة", "cloud compliance and open findings are measured each quarter", ["Cloud security KPI report, Q3 2026", "Findings trend"]),
"3.4.3.4 a": ("Cloud adoption process", "إجراءات اعتماد الخدمات السحابية", "new cloud services need a risk assessment and approval before use", ["Cloud adoption procedure", "Cloud risk assessments, 2026"]),
"3.4.3.4 b": ("Data location in Saudi Arabia", "موقع البيانات داخل المملكة", "bank data in the cloud is stored in Saudi regions", ["Cloud provider data residency confirmation", "Cloud region configuration"]),
"3.4.3.4 c": ("Data use limits", "حدود استخدام البيانات", "the contract stops the provider from using bank data for other purposes", ["Cloud contract data use clause", "Legal review"]),
"3.4.3.4 d": ("Provider security controls", "ضوابط أمن المزود", "the provider holds ISO 27001 and its controls were reviewed", ["Provider ISO 27001 certificate", "Provider security review"]),
"3.4.3.4 e": ("Data segregation", "فصل البيانات", "bank data is kept in a separate tenant with its own encryption keys", ["Tenant design document", "Key management configuration"]),
"3.4.3.4 f": ("Cloud business continuity", "استمرارية الأعمال في السحابة", "cloud services have backup and failover that were tested", ["Cloud DR test report, 2026", "Backup configuration"]),
"3.4.3.4 g": ("Audit and monitoring rights", "حق التدقيق والمراقبة", "the bank can audit the provider and receives monitoring reports", ["Cloud contract audit clause", "Provider SOC 2 report"]),
"3.4.3.4 h": ("Exit and termination", "الخروج وإنهاء العقد", "the contract covers termination rights, data return and deletion", ["Cloud contract exit clause", "Exit plan"]),
})
