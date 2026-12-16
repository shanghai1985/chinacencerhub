# -*- coding: utf-8 -*-
"""放疗科普专题内容（V3.2）。
资料来源：腾讯医典「放射治疗」词条、科普中国·李永恒教授访谈（放疗前中后全流程
注意事项）、北京协和医院《说说放疗那点事儿》、《中国肿瘤患者管理核心科普知识
(2026)》放射治疗篇。均为公开科普内容，整理编译用于患者教育。"""

RT_POSTS = [
    {
        'slug': 'what-is-radiotherapy',
        'title_zh': '放射治疗是什么——原理、类型与适应情形',
        'title_en': 'What Is Radiotherapy? Principles, Types and Indications',
        'exc_zh': '放射治疗利用高能射线精准打击肿瘤细胞。了解外照射与内照射的主要类型、哪些情形适合放疗，以及现代精准放疗如何保护正常组织。',
        'exc_en': 'Radiotherapy uses high-energy beams to destroy cancer cells precisely. Learn the main types, when it is used, and how modern techniques protect healthy tissue.',
        'body_zh': '''放射治疗（简称放疗）是利用高能射线——例如加速器产生的X射线、电子线，以及质子束等粒子束——杀灭肿瘤细胞的一种治疗手段。射线进入人体后，会把能量沉积在细胞内，损伤肿瘤细胞的遗传物质，使其失去继续分裂和增殖的能力，从而达到根治肿瘤、控制病情或缓解症状的目的。

从照射方式看，放疗主要分为两大类。**外照射**最为常用，射线从体外的治疗机发出，穿过皮肤到达肿瘤，包括常规放疗、三维适形放疗、调强放疗（IMRT）、立体定向放疗（SBRT）和图像引导放疗（IGRT）等技术。**内照射**（近距离治疗）则是把放射源放入或靠近肿瘤，例如后装治疗、放射性粒子植入和敷贴治疗。

放疗的用途非常广泛：早期肿瘤可以单纯放疗根治；手术后残留或复发的病灶可用放疗控制；根治性手术后的预防性照射能降低复发风险；对中晚期患者，放疗可以缓解疼痛、压迫等症状，显著改善生活质量。

很多人担心"射线不分敌我"。实际上，现代放疗的射程与剂量都可以精确控制：多叶光栅、影像引导等技术让靶区受到足量照射的同时，把周围正常组织的受量降到最低。治疗计划由医生与物理师共同设计并反复验证，这正是精准放疗"打击准、损伤小"的基础。'''
,
        'body_en': '''Radiotherapy uses high-energy beams such as X-rays, electrons or protons to damage the DNA of cancer cells so they can no longer divide. It can cure tumours, control disease after surgery, or relieve symptoms in advanced stages.

There are two main categories. External beam radiotherapy delivers radiation from a machine outside the body and includes 3D conformal, IMRT, SBRT and image-guided techniques. Brachytherapy (internal radiotherapy) places a radiation source close to the tumour, such as afterloading treatment or permanent seed implantation.

Modern radiotherapy is highly precise: the beam shape, dose and range are planned and verified by doctors and physicists together, maximising tumour dose while protecting surrounding healthy tissue.''',
    },
    {
        'slug': 'radiotherapy-process',
        'title_zh': '放疗全流程：从定位到治疗结束',
        'title_en': 'The Radiotherapy Journey: From Simulation to the Last Session',
        'exc_zh': '一次完整的放疗要经过模拟定位、计划设计、治疗验证和分次执行四个阶段。了解每个环节会发生什么，单次治疗大约只需10分钟左右。',
        'exc_en': 'A full course of radiotherapy involves simulation, planning, verification and daily treatment sessions of about ten minutes each.',
        'body_zh': '''放疗不是"照一次就结束"，而是一个分阶段的严谨流程。第一步是**模拟定位**：您会以固定的体位（常用热塑膜、真空垫或发泡胶固定）在CT模拟机上进行扫描，体表会画出参考标记线。这些数据是后续所有治疗的"地图"。

第二步是**计划设计**：医生在影像上逐层勾画需要照射的肿瘤靶区和需要保护的正常器官，给出处方剂量；物理师据此设计照射方案，反复优化剂量分布；最后由医生评估确认。第三步是**治疗验证**：正式治疗前会进行位置验证和剂量验证，确保"照得准、剂量对"。

第四步是**计划执行**。第一次治疗时，技师会按定位时的体位摆位，并采集射野影像确认位置；此后每次治疗前都进行核对，每周还会复查并采集影像，必要时调整计划。真正照射的时间通常只有一到两分钟，从摆位到结束，单次治疗一般在10分钟左右，无痛、无创，治疗过程中您只需保持不动、正常呼吸即可。

一个疗程通常持续数周，每周治疗5次，具体次数与节奏由病种和治疗方案决定。整个流程中，任何一个环节发现问题都会被叫停核查——严谨，正是放疗安全与疗效的保障。'''
,
        'body_en': '''Radiotherapy proceeds in stages: simulation with immobilisation devices and CT scanning, planning where doctors outline targets and organs at risk, verification of position and dose, and finally daily treatment sessions.

A single session takes about ten minutes from set-up to finish; the beam-on time itself is only one to two minutes. Treatment is painless, and courses typically run for several weeks with five sessions per week, adjusted by diagnosis and plan.''',
    },
    {
        'slug': 'radiotherapy-preparation',
        'title_zh': '放疗前的准备清单：这些事提前做',
        'title_en': 'Preparing for Radiotherapy: A Practical Checklist',
        'exc_zh': '头颈部放疗前要处理牙齿，盆腔放疗前要做好肠道膀胱准备，治疗期间保持体重与体位稳定——放疗前的充分准备能让治疗更精准、更顺利。',
        'exc_en': 'Dental care before head-and-neck radiotherapy, bowel and bladder preparation for pelvic fields, and stable weight all make treatment more precise.',
        'body_zh': '''放疗前通常无需特殊准备，医生会安排定位等事宜，但有几类特殊情况值得提前注意。

**头颈部肿瘤患者**：放疗开始前应到口腔科洁牙，修补或拔除无法保留的坏牙。这能明显减少放疗中及放疗后的口腔感染、溃疡和放射性龋齿。头部照射的患者需提前剪短或剃除头发，便于固定和标记。

**盆腔外照射患者**：定位与每次治疗前可能需要进行肠道和膀胱准备，具体方案由放疗科根据照射部位与定位计划制定——例如是否使用缓泻剂、何时排空膀胱、饮水多少等，请严格按治疗团队的个体化指示执行，不要照搬他人方案。涉及宫颈或阴道的治疗，其局部护理（如是否需要冲洗）须由主管医生个别指导，仅在团队明确要求时按指定方法进行。

**所有患者**：从体位固定开始到最后一次治疗结束，若无特殊要求，请保持体重稳定、体位姿势一致——体重的明显变化会让固定膜不再贴合，影响定位精度。疼痛难以保持体位的患者，可提前告知医生，于每次治疗前使用止痛药。

此外，请主动向医生提供既往病史、病理报告与治疗记录；签署知情同意书时，有任何疑问都要当面问清。家属可以帮患者准备宽松、柔软的棉质衣物，避免治疗区域受到摩擦。'''
,
        'body_en': '''Most patients need no special preparation, but a few points matter. Head-and-neck patients should have dental cleaning and treatment of problem teeth before starting, to reduce infection and radiation caries. Head patients may need hair clipped or shaved for immobilisation.

Pelvic external-beam patients may need bowel and bladder preparation, but the exact protocol is individualised by the radiotherapy team according to the treatment site and plan — follow your team's instructions rather than generic advice. Care of the cervix or vagina during treatment should be guided individually by your doctor.

Bring your medical records, ask questions before signing the consent form, and prepare soft, loose cotton clothing to reduce friction on the treatment area.''',
    },
    {
        'slug': 'radiotherapy-side-effects',
        'title_zh': '放疗副作用应对：皮肤护理与症状管理',
        'title_en': 'Managing Radiotherapy Side Effects and Skin Care',
        'exc_zh': '放疗副作用多与照射部位相关，且大多可控、可缓解。掌握皮肤护理要点、按医嘱定期复查血常规、及时向医生反馈，绝大多数患者都能顺利完成治疗。',
        'exc_en': 'Most side effects are localised, manageable and temporary. Gentle skin care, regular blood-count monitoring as scheduled by your team, and prompt reporting keep treatment on track.',
        'body_zh': '''放疗的副作用主要分两类。**局部反应**与照射部位相关：例如放射性皮炎、口腔及食管黏膜炎、放射性肺炎、肠炎、膀胱炎等，严重程度与剂量、照射面积和分割方式有关。**全身反应**以疲劳和骨髓抑制为主，表现为白细胞、红细胞或血小板减少。

**皮肤护理是最重要的自我管理环节**：照射区域皮肤应保持清洁干燥，用温水轻柔冲洗，避免使用肥皂、酒精等刺激性物品；穿宽松柔软的棉质衣物，颈部照射尽量穿低领或圆领上衣，减少衣领摩擦；切勿抓挠，照射区避免使用胶布和膏药；严格防晒，未经医生同意不要在照射区涂抹任何药膏、乳液或偏方。皮肤出现破溃时，遵医嘱使用外用药预防感染、促进愈合。

**骨髓抑制要早发现**：血常规复查频率由主诊团队根据照射范围、合并治疗与血象情况安排（部分方案会定期监测），按预约时间检查即可，指标异常及时就医，必要时医生会使用升血药物。口腔黏膜炎可通过漱口水、保持口腔清洁来预防和缓解；恶心、腹泻等症状也都有相应的药物处理。

出现任何不适，第一时间告诉主管医生或护士，切勿隐瞒或自行停疗。绝大多数副作用可控、可缓解；是否需要调整或中断治疗，由医生根据您的具体情况评估决定。急性反应大多在治疗结束后数周至数月内逐渐消退。'''
,
        'body_en': '''Side effects are either local (radiation dermatitis, mucositis, pneumonitis, enteritis, cystitis) or systemic (fatigue and bone-marrow suppression with falling blood counts).

Skin care is essential: keep the treated skin clean and dry, wash gently with warm water only, avoid soap and alcohol, wear loose cotton clothing, do not scratch, avoid tape and plasters on the field, protect the area from sun, and apply nothing to it without medical advice.

Have blood counts checked as scheduled by your care team (some protocols include regular monitoring), report any symptom promptly, and never stop treatment on your own — the doctor decides whether to adjust the plan. Most acute effects settle within weeks to months after treatment ends.''',
    },
    {
        'slug': 'radiotherapy-nutrition',
        'title_zh': '放疗期间的营养与饮食：怎么吃才对',
        'title_en': 'Nutrition During Radiotherapy: Eating Well Matters',
        'exc_zh': '放疗期间没有绝对的饮食禁忌，核心是加强营养：高蛋白、充足热量与维生素。"吃太好会喂大肿瘤"是误区，营养不良才会影响疗效。',
        'exc_en': 'There are no absolute dietary restrictions during radiotherapy. Adequate protein, calories and vitamins support treatment — "eating well feeds the tumour" is a myth.',
        'body_zh': '''放疗期间身体消耗大，需要充足均衡的营养来支持治疗、修复组织和维持免疫力。核心原则是：**高蛋白、充足的水分与热量、富含维生素、易消化、少刺激**。推荐多吃鱼、瘦肉、鸡蛋、豆制品和新鲜蔬菜水果，以均衡膳食为主要来源；如考虑服用任何维生素或营养补充剂，请先与主诊团队沟通，不宜自行大量服用。

一个流传很广的误区是"吃得太好会喂大肿瘤"。这是错误的——肿瘤是消耗性疾病，营养不良反而会削弱对治疗的耐受力和疗效，加重毒性反应、延缓恢复。请保证充足能量摄入，不必刻意忌口。

饮食可以结合照射部位灵活调整：出现口腔溃疡或食管炎时，减少辛辣食物，选择温凉的流质或半流质，避免刺激黏膜；盆腔照射出现腹泻时，减少辛辣、生冷食物，减轻肠道刺激。进食困难时，可在医生指导下使用肠内营养制剂补充能量和营养素。

除了饮食，保持适度运动和良好心态同样重要：推荐每天散步等有氧运动；放疗期间若以轻体力、脑力工作为主且反应不明显，可以正常工作、生活和学习，这对身心恢复都有帮助。'''
,
        'body_en': '''Nutrition needs rise during radiotherapy. Aim for a high-protein, high-calorie, vitamin-rich and easily digestible diet with plenty of fluids: fish, lean meat, eggs, soy products and fresh produce. The myth that "eating well feeds the tumour" is wrong — malnutrition, not good nutrition, undermines treatment.

Adjust food texture to your symptoms: soft or liquid foods for mouth and oesophagus soreness, and less spicy or cold food if you have diarrhoea from pelvic treatment. Oral nutritional supplements can help if eating becomes difficult.

Light exercise such as daily walking is encouraged, and most patients can continue normal work and daily life during treatment.''',
    },
    {
        'slug': 'radiotherapy-myths',
        'title_zh': '放疗常见误区与生活问答',
        'title_en': 'Radiotherapy Myths and Everyday Questions',
        'exc_zh': '外照射治疗后体内没有辐射，不会影响家人；副作用大多可控；治疗结束后1个月复查并长期随访——一次说清患者最关心的问题。',
        'exc_en': 'No radiation remains in your body after external beam treatment; most side effects are manageable; follow-up starts about one month after the last session.',
        'body_zh': '''**放疗时我体内有辐射吗？会影响家人吗？**常规外照射本身不带放射性——射线只在开机瞬间存在，离开治疗室后您身体里没有任何辐射源，可以正常接触家人。只有接受粒子植入等体内放射性残留的治疗时才需要短期防护，医生会给出明确指引。

**副作用会持续一辈子吗？**绝大多数急性副作用（皮肤反应、黏膜炎、疲劳）会在治疗结束后几周至几个月内逐渐消退。少数远期反应（如组织纤维化、口干恢复较慢）发生率已因精准放疗大幅降低，且多数经对症处理后能明显缓解。

**出现副作用要停疗吗？**不需要自行决定。医生有成熟的预防和管理策略，绝大多数副作用可控、可缓解，通常不影响疗程连续进行；只有严重、罕见的情况下医生才会权衡调整。

**放疗期间能正常生活吗？**可以。保持体表标记线清晰（变淡及时找医生描画，切勿自己描）、治疗时体位稳定、加强营养与皮肤护理，是保证疗效的关键。轻强度工作可正常进行，感觉疲劳则适当休息。

**治疗后如何复查？**一般放疗结束后1个月复查评估疗效，之后按医嘱长期定期随访；如出现新症状不必等到复查时间，及时就医。家人的陪伴与安慰，对保持积极心态同样重要。'''
,
        'body_en': '''**Is there radiation in my body after treatment?** No. External beam radiation exists only while the machine is on; you can safely be around family. Only seed implants need short-term precautions.

**Will side effects last forever?** Most acute effects settle within weeks to months. Late effects are far less common with modern precise techniques and usually manageable.

**Should treatment stop if I feel unwell?** Tell your team first — most effects are controlled without interruption, and only serious rare reactions prompt plan changes.

**Can I live normally during treatment?** Yes: keep the skin marks clear, stay still at each session, eat well and mind your skin. Follow-up starts about one month after treatment and continues long term.''',
    },
]

RT_FAQS = [
    ('放疗时我体内有辐射吗？会伤到家人吗？',
     '常规外照射治疗时射线只存在于开机瞬间，离开治疗室后体内没有任何辐射源，可以正常与家人相处。仅粒子植入等内照射治疗需短期防护，请遵医嘱。'),
    ('放疗疼吗？一次治疗要多长时间？',
     '放疗本身无痛、无创。从摆位到治疗结束一般每次10分钟左右，真正照射的时间只有一到两分钟，过程中保持不动、正常呼吸即可。'),
    ('出现副作用需要停止放疗吗？',
     '绝大多数副作用可控、可缓解，通常不需要中断治疗。出现不适及时告知医生或护士，切勿隐瞒或自行处理；只有严重、罕见反应时医生才会权衡调整方案。'),
    ('放疗副作用会持续一辈子吗？',
     '急性反应（皮肤、黏膜炎、疲劳等）多在治疗后数周至数月内消退。少数远期反应的发生率已因精准放疗大幅降低，且多可经对症处理明显缓解。'),
    ('吃得太好会把肿瘤"喂大"吗？',
     '不会。这是常见误区。肿瘤是消耗性疾病，营养不良才会削弱治疗耐受力和疗效。放疗期间推荐高蛋白、高热量、高维生素饮食。'),
    ('放疗期间可以正常工作吗？',
     '视个人情况而定：以脑力劳动为主、强度较轻且不良反应不明显时可以正常工作；若强度大、易疲劳，建议适当休息，有利于恢复。'),
    ('放疗结束后多久复查？',
     '一般治疗后1个月复查评估疗效，之后长期定期随访。如出现新症状或不适，不必等到复查时间，应及时就医。'),
    ('头颈部放疗前为什么要看牙？',
     '放疗前洁牙、修补或拔除坏牙，能显著减少放疗中及放疗后的口腔感染、溃疡和放射性龋齿风险。'),
]

# 四语常见问答（V12.2 多语言）：key 为语言代码
RT_FAQS_I18N = {
'en': [
    ('Will I have radiation in my body during radiotherapy? Will it harm my family?',
     'With conventional external beam radiotherapy, radiation exists only while the machine is on. Once you leave the treatment room there is no radiation source in your body, and you can be around family normally. Only internal treatments such as seed implants require short-term precautions — follow your doctor\u2019s advice.'),
    ('Does radiotherapy hurt? How long does one session take?',
     'Radiotherapy itself is painless and non-invasive. From positioning to finish, a session usually takes about 10 minutes; the actual irradiation lasts only one to two minutes. Just stay still and breathe normally.'),
    ('Do side effects mean I have to stop radiotherapy?',
     'Most side effects are controllable and relievable, and treatment rarely needs interruption. Tell your doctor or nurse promptly about any discomfort; only severe or rare reactions will lead your doctor to adjust the plan.'),
    ('Will radiotherapy side effects last a lifetime?',
     'Acute reactions (skin changes, mucositis, fatigue) usually fade within weeks to months after treatment. The incidence of late effects has dropped considerably with precision radiotherapy, and most can be clearly relieved with proper care.'),
    ('Will eating well \u201cfeed\u201d the tumor?',
     'No \u2014 that is a common myth. Cancer is a wasting disease; malnutrition is what weakens treatment tolerance and efficacy. A high-protein, high-calorie, vitamin-rich diet is recommended during radiotherapy.'),
    ('Can I keep working during radiotherapy?',
     'It depends: if your work is mainly mental, light, and side effects are mild, you can usually keep working; if it is physically demanding or you tire easily, proper rest is advised to aid recovery.'),
    ('How soon after radiotherapy should I have follow-up visits?',
     'Usually the treatment effect is reviewed about one month after therapy, followed by long-term regular follow-up. If new symptoms or discomfort appear, seek medical care promptly instead of waiting for the next visit.'),
    ('Why do I need a dental check before head-and-neck radiotherapy?',
     'Cleaning, repairing, or extracting problem teeth before treatment significantly reduces the risk of oral infections, ulcers, and radiation caries during and after radiotherapy.'),
],
'ru': [
    ('Остаётся ли радиация в моём теле во время лучевой терапии? Опасно ли это для близких?',
     'При обычной дистанционной лучевой терапии излучение существует только в момент работы аппарата. После выхода из процедурной в теле нет источников радиации — можно нормально общаться с близкими. Кратковременные меры предосторожности нужны лишь при внутренней терапии (например, имплантации зёрен) — следуйте указаниям врача.'),
    ('Больно ли это? Сколько длится один сеанс?',
     'Лучевая терапия безболезненна и неинвазивна. От укладки до конца сеанса обычно проходит около 10 минут, само облучение длится лишь одну-две минуты. Достаточно сохранять неподвижность и дышать нормально.'),
    ('Нужно ли прекращать лечение из-за побочных эффектов?',
     'Подавляющее большинство побочных эффектов контролируется и снимается, прерывание курса обычно не требуется. Сообщайте врачу или медсестре о любом дискомфорте; лишь при тяжёлых или редких реакциях врач скорректирует план.'),
    ('Сохранятся ли побочные эффекты на всю жизнь?',
     'Острые реакции (кожные, воспаление слизистых, усталость) обычно проходят в течение недель или месяцев после лечения. Частота отдалённых реакций благодаря точности современной терапии заметно снизилась, и большинство из них хорошо поддаются симптоматическому лечению.'),
    ('Может ли хорошее питание «накормить» опухоль?',
     'Нет, это распространённое заблуждение. Рак истощает организм, и именно недостаточное питание снижает переносимость и эффективность лечения. Во время лучевой терапии рекомендуется питание с высоким содержанием белка, калорий и витаминов.'),
    ('Можно ли работать во время лучевой терапии?',
     'Зависит от ситуации: при умственной, нетяжёлой работе и слабо выраженных реакциях работать можно; при больших нагрузках и быстрой утомляемости лучше отдыхать — это помогает восстановлению.'),
    ('Когда после лечения нужно проходить обследования?',
     'Обычно эффект лечения оценивают примерно через месяц, далее — регулярное длительное наблюдение. При появлении новых симптомов не ждите планового визита, обращайтесь к врачу сразу.'),
    ('Почему перед облучением головы и шеи нужно посетить стоматолога?',
     'Чистка, лечение или удаление проблемных зубов до терапии заметно снижает риск инфекций полости рта, язв и лучевого кариеса во время и после лечения.'),
],
'vi': [
    ('Trong quá trình xạ trị, cơ thể tôi có phóng xạ không? Có ảnh hưởng đến gia đình không?',
     'Với xạ trị ngoài thông thường, tia xạ chỉ tồn tại khi máy hoạt động. Sau khi rời phòng điều trị, cơ thể không còn nguồn phóng xạ, bạn có thể sinh hoạt bình thường với người thân. Chỉ các điều trị trong cơ thể (như cấy hạt) mới cần phòng ngừa ngắn hạn theo hướng dẫn của bác sĩ.'),
    ('Xạ trị có đau không? Một buổi kéo dài bao lâu?',
     'Xạ trị không đau, không xâm lấn. Từ đặt tư thế đến kết thúc thường khoảng 10 phút mỗi buổi, thời gian chiếu xạ thực tế chỉ một đến hai phút; bạn chỉ cần nằm yên và thở bình thường.'),
    ('Có tác dụng phụ thì có phải ngừng xạ trị không?',
     'Phần lớn tác dụng phụ kiểm soát và cải thiện được, thường không cần gián đoạn điều trị. Hãy báo ngay cho bác sĩ hoặc điều dưỡng khi thấy khó chịu; chỉ khi phản ứng nặng hoặc hiếm gặp, bác sĩ mới cân nhắc điều chỉnh phác đồ.'),
    ('Tác dụng phụ có kéo dài cả đời không?',
     'Phản ứng cấp tính (da, viêm niêm mạc, mệt mỏi) thường thuyên giảm trong vài tuần đến vài tháng sau điều trị. Tỷ lệ phản ứng muộn đã giảm nhiều nhờ xạ trị chính xác, và phần lớn có thể cải thiện rõ rệt bằng điều trị triệu chứng.'),
    ('Ăn tốt có "nuôi to" khối u lên không?',
     'Không — đây là quan niệm sai rất phổ biến. Ung thư là bệnh gây tiêu hao, chính dinh dưỡng kém mới làm giảm khả năng chịu trị và hiệu quả điều trị. Trong quá trình xạ trị nên ăn nhiều đạm, nhiều năng lượng, giàu vitamin.'),
    ('Trong lúc xạ trị có làm việc bình thường được không?',
     'Tùy tình trạng: nếu công việc chủ yếu là trí óc, cường độ nhẹ và tác dụng phụ không rõ rệt thì vẫn có thể làm việc; nếu cường độ cao, dễ mệt mỏi, nên nghỉ ngơi hợp lý để hồi phục.'),
    ('Sau khi kết thúc xạ trị bao lâu thì tái khám?',
     'Thường đánh giá hiệu quả điều trị sau khoảng 1 tháng, sau đó theo dõi định kỳ lâu dài. Nếu xuất hiện triệu chứng mới hoặc khó chịu, đừng đợi đến ngày tái khám mà nên đi khám ngay.'),
    ('Trước xạ trị vùng đầu cổ tại sao phải khám răng?',
     'Cạo vôi, trám hoặc nhổ răng hỏng trước điều trị giúp giảm rõ rệt nguy cơ nhiễm trùng miệng, loét và sâu răng do xạ trong và sau quá trình điều trị.'),
],
}

RT_IMG = '/static/img/equipment/linac.webp'
