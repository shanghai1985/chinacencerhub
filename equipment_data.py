# -*- coding: utf-8 -*-
"""V2.4 设备相关页数据：10 个设备，中英双语。
每个区块保持 V2.3 关于页的显示格式：标题 + 概述 + 5 个标题位 + 更多入口。
所有文案可由后台「界面文字」页编辑（ui 表，key 见 UI_ENTRIES）。
"""

# 设备顺序 = 用户指定顺序
DEVICES = [
    {
        'slug': 'linac',
        'sort': 0,
        'zh': '医用直线加速器', 'en': 'Medical Linear Accelerator',
        'h_zh': '医用直线加速器', 'h_en': 'Medical Linear Accelerator',
        'd_zh': '医用直线加速器是现代放射治疗的主力设备，通过高频电磁场加速电子产生高能 X 射线或电子线，配备多叶准直器与影像引导系统，支持调强放疗（IMRT）、容积旋转调强（VMAT）等精准照射技术。',
        'd_en': 'The medical linear accelerator is the workhorse of modern radiotherapy. It uses high-frequency electromagnetic fields to accelerate electrons into high-energy X-ray or electron beams, with multileaf collimators and image guidance for IMRT and VMAT.',
        'items': [
            ('设备组成', 'Machine Components', '加速管、多叶准直器、影像引导系统、治疗床与控制系统。', 'Accelerating waveguide, multileaf collimator, image guidance, couch and control system.'),
            ('相关费用', 'Related Costs', '治疗费用因地区、医院与技术方案而异，须以就诊机构实际报价为准。', 'Costs vary by region, hospital and technique — confirm with your treating institution.'),
            ('工作原理', 'How It Works', '电子被加速后撞击靶产生高能 X 射线，经准直成形后按计划照射肿瘤。', 'Accelerated electrons hit a target to produce high-energy X-rays, shaped and delivered to the tumor per plan.'),
            ('临床应用', 'Clinical Uses', '覆盖头颈、胸腹、盆腔等多部位肿瘤，支持 IMRT、VMAT、SBRT 等技术。', 'Treats tumors across head & neck, thorax, abdomen and pelvis with IMRT, VMAT and SBRT.'),
            ('治疗流程', 'Treatment Workflow', '定位 CT → 靶区勾画 → 计划设计 → 计划验证 → 每日影像引导照射。', 'CT simulation → contouring → planning → plan verification → daily image-guided delivery.'),
        ],
    },
    {
        'slug': 'tomo',
        'sort': 1,
        'zh': 'TOMO-C', 'en': 'TOMO-C',
        'h_zh': 'TOMO-C', 'h_en': 'TOMO-C',
        'd_zh': 'TOMO C 螺旋断层放疗系统把 CT 扫描与放疗整合在一台设备上，机架旋转照射实现螺旋式断层治疗，擅长多靶点、大面积与复杂形状肿瘤的剂量雕刻，具备自适应放疗能力。',
        'd_en': 'TOMO C helical tomotherapy integrates CT imaging and radiotherapy in one gantry. It delivers helical, tomographic treatment and excels at dose painting for multiple targets and large complex volumes, with adaptive planning.',
        'items': [
            ('设备组成', 'Machine Components', '螺旋机架、64 叶准直器、机载 MVCT、治疗床与计划系统。', 'Helical gantry, 64-leaf collimator, onboard MVCT, couch and planning system.'),
            ('工作原理', 'How It Works', '边旋转边出束，像 CT 一样逐层照射，实现剂量沿靶区分布。', 'Beam-on while rotating, slice by slice like a CT, painting dose along the target.'),
            ('临床应用', 'Clinical Uses', '多发病灶、全脑全脊髓、大体积及复杂形状肿瘤。', 'Multiple lesions, craniospinal irradiation and large irregular targets.'),
            ('治疗流程', 'Treatment Workflow', '定位 → 自适应计划 → MVCT 每日校准 → 螺旋照射。', 'Simulation → adaptive planning → daily MVCT alignment → helical delivery.'),
            ('常见问答', 'Common Questions', '与常规加速器有何不同、治疗时间、图像引导的作用。', 'How it differs from a linac, treatment time and the role of image guidance.'),
        ],
    },
    {
        'slug': 'cyberknife',
        'sort': 2,
        'zh': '射波刀', 'en': 'CyberKnife',
        'h_zh': '射波刀', 'h_en': 'CyberKnife',
        'd_zh': '射波刀是机器人立体定向放射外科系统，机械臂可从多个角度灵活照射，并借助实时影像追踪肿瘤随呼吸的运动，实现亚毫米级、无创的精准治疗。',
        'd_en': 'CyberKnife is a robotic stereotactic radiosurgery system. Its articulated arm delivers beams from many angles while real-time imaging tracks tumor motion with breathing for sub-millimeter, non-invasive precision.',
        'items': [
            ('设备组成', 'Machine Components', '机械臂、X 射线球管、实时影像追踪系统与呼吸同步模块。', 'Robotic arm, X-ray sources, real-time tracking system and respiratory synchronization.'),
            ('工作原理', 'How It Works', '实时追踪靶区位置并动态调整机械臂，实现亚毫米级精度的分割照射。', 'Real-time target tracking dynamically guides the arm for sub-millimeter fractional delivery.'),
            ('临床应用', 'Clinical Uses', '颅内小病灶、脊柱、肺、肝等随呼吸运动的肿瘤及不宜手术者。', 'Small intracranial lesions, spine, lung and liver tumors, and non-surgical candidates.'),
            ('治疗流程', 'Treatment Workflow', '影像定位 → 追踪标记或骨骼追踪 → 分次照射 → 疗效随访。', 'Imaging → fiducial or skeletal tracking → fractionated delivery → follow-up.'),
            ('常见问答', 'Common Questions', '是否需要植入标记、疗程次数、与伽马刀的区别。', 'Whether markers are needed, number of sessions and how it differs from Gamma Knife.'),
        ],
    },
    {
        'slug': 'gamma-knife',
        'sort': 3,
        'zh': '伽马刀', 'en': 'Gamma Knife',
        'h_zh': '伽马刀', 'h_en': 'Gamma Knife',
        'd_zh': '伽马刀是立体定向放射外科的经典设备，利用数百束钴-60 伽马射线聚焦于颅内病灶，单次或少数几次照射即可完成治疗，无需开颅。',
        'd_en': 'Gamma Knife is a classic stereotactic radiosurgery system that concentrates hundreds of cobalt-60 beams on intracranial targets, treating lesions in one or a few sessions without open surgery.',
        'items': [
            ('设备组成', 'Machine Components', '钴-60 放射源、准直器头盔、立体定向头架与影像系统。', 'Cobalt-60 sources, collimator helmet, stereotactic frame and imaging system.'),
            ('工作原理', 'How It Works', '数百束射线在焦点处汇聚成高剂量，单束对沿途组织剂量很低。', 'Hundreds of beams converge at the focus into a high dose while each beam spares the path.'),
            ('临床应用', 'Clinical Uses', '脑转移瘤、听神经瘤、动静脉畸形等功能性颅内疾病。', 'Brain metastases, vestibular schwannoma, AVM and other functional intracranial lesions.'),
            ('治疗流程', 'Treatment Workflow', '安装头架 → MRI/CT 定位 → 计划设计 → 单次或分次聚焦照射。', 'Frame placement → MRI/CT → planning → single or few-session focused delivery.'),
            ('常见问答', 'Common Questions', '是否需要开颅、一次能治几个病灶、术后注意事项。', 'Whether surgery is needed, how many lesions can be treated and post-care.'),
        ],
    },
    {
        'slug': 'brachytherapy',
        'sort': 4,
        'zh': '后装', 'en': 'Brachytherapy',
        'h_zh': '后装近距离放疗', 'h_en': 'Brachytherapy',
        'd_zh': '后装近距离放疗把放射源通过施源器临时送入肿瘤附近或体腔内，近距离照射让肿瘤获得高剂量，而周围正常组织受量迅速下降。',
        'd_en': 'Brachytherapy places radioactive sources temporarily inside or next to the tumor through applicators, delivering a high local dose while sparing surrounding tissue.',
        'items': [
            ('设备组成', 'Machine Components', '后装机、放射源、施源器、定位影像与剂量计划系统。', 'Afterloader, radioactive source, applicators, imaging and dose planning system.'),
            ('工作原理', 'How It Works', '源在肿瘤附近停留预设时间，剂量随距离快速衰减，保护周边器官。', 'The source dwells near the tumor for a set time; dose falls off rapidly to protect organs.'),
            ('临床应用', 'Clinical Uses', '宫颈癌、子宫内膜癌、前列腺癌及部分乳腺、皮肤肿瘤。', 'Cervical and endometrial cancer, prostate cancer and selected breast or skin tumors.'),
            ('治疗流程', 'Treatment Workflow', '置入施源器 → 影像定位 → 计划设计 → 后装照射 → 取出施源器。', 'Applicator placement → imaging → planning → afterloading → removal.'),
            ('常见问答', 'Common Questions', '是否住院、疗程安排、对周围人的辐射影响。', 'Hospital stay, treatment schedule and radiation safety for family members.'),
        ],
    },
    {
        'slug': 'zap-x',
        'sort': 5,
        'zh': 'ZAP-X', 'en': 'ZAP-X',
        'h_zh': 'ZAP-X 陀螺仪放射外科', 'h_en': 'ZAP-X Gyroscopic Radiosurgery',
        'd_zh': 'ZAP-X 火星舟放射外科机器人是一种自屏蔽式脑部立体定向放射外科系统，采用球形治疗头与陀螺旋转设计，无需钴源更换、无需专用机房屏蔽，以图像引导聚焦照射颅内病灶。',
        'd_en': 'ZAP-X is a gyroscopic radiosurgery system with a self-shielded design and spherical treatment head, eliminating cobalt source replacement and heavy room shielding while focusing image-guided beams on intracranial targets.',
        'items': [
            ('设备组成', 'Machine Components', '球形自屏蔽治疗头、陀螺旋转机架、直线加速器与影像引导系统。', 'Self-shielded spherical head, gyroscopic gantry, linac and image guidance.'),
            ('工作原理', 'How It Works', '治疗头绕多个轴旋转，从数百个角度聚焦到颅内靶点，正常组织受量低。', 'The head rotates on multiple axes, focusing from hundreds of angles on the intracranial target.'),
            ('临床应用', 'Clinical Uses', '颅内转移瘤、良性脑肿瘤、脑血管畸形及头颈部病灶。', 'Brain metastases, benign brain tumors, vascular malformations and head-and-neck lesions.'),
            ('治疗流程', 'Treatment Workflow', '影像定位 → 计划设计 → 图像引导校准 → 无框或轻框分次照射。', 'Imaging → planning → image-guided alignment → frameless or light-frame fractionated delivery.'),
            ('常见问答', 'Common Questions', '与伽马刀的区别、是否需要机房屏蔽、治疗舒适度。', 'How it differs from Gamma Knife, shielding requirements and treatment comfort.'),
        ],
    },
    {
        'slug': 'proton',
        'sort': 6,
        'zh': '质子重离子', 'en': 'Proton & Heavy Ion',
        'h_zh': '质子重离子治疗', 'h_en': 'Proton and Heavy Ion Therapy',
        'd_zh': '质子与重离子治疗利用带电粒子在射程末端释放能量形成「布拉格峰」，在肿瘤处沉积高剂量后剂量骤降，显著减少对后方正常组织的照射。',
        'd_en': 'Proton and heavy-ion therapy exploits the Bragg peak, depositing a high dose at the end of the particle range with a sharp fall-off beyond, sparing normal tissue.',
        'items': [
            ('设备组成', 'Machine Components', '离子源、回旋/同步加速器、束流输运与旋转机架、治疗床。', 'Ion source, cyclotron/synchrotron, beam transport, rotating gantry and couch.'),
            ('工作原理', 'How It Works', '带电粒子在射程末端释放峰值剂量后迅速停止，实现「定点爆破」。', 'Charged particles release a peak dose at the end of range then stop sharply.'),
            ('临床应用', 'Clinical Uses', '儿童肿瘤、邻近重要器官的肿瘤、颅底与脊柱旁病灶。', 'Pediatric tumors, lesions near critical organs, skull base and paraspinal targets.'),
            ('治疗流程', 'Treatment Workflow', '定位 → 射程与计划设计 → 影像验证 → 分次照射。', 'Simulation → range and plan design → imaging verification → fractionated delivery.'),
            ('常见问答', 'Common Questions', '与光子放疗的差异、适用人群、费用与可及性。', 'Differences from photon therapy, who benefits, cost and availability.'),
        ],
    },
    {
        'slug': 'pet-ct',
        'sort': 7,
        'zh': 'PET-CT', 'en': 'PET-CT',
        'h_zh': 'PET-CT', 'h_en': 'PET-CT',
        'd_zh': 'PET-CT 把正电子发射断层显像与 CT 融合，一次检查同时提供代谢功能与解剖结构信息，在肿瘤早期发现、分期、疗效评估与复发监测中发挥重要作用。',
        'd_en': 'PET-CT fuses positron emission tomography with CT, providing metabolic and anatomical information in one exam for detection, staging, response assessment and recurrence monitoring.',
        'items': [
            ('设备组成', 'Machine Components', 'PET 探测器环、CT 机架、显像剂注射与图像融合工作站。', 'PET detector ring, CT gantry, tracer injection and image fusion workstation.'),
            ('工作原理', 'How It Works', '示踪剂在代谢活跃组织聚集，PET 捕捉信号并与 CT 解剖图像融合。', 'Tracer accumulates in metabolically active tissue; PET signal is fused with CT anatomy.'),
            ('临床应用', 'Clinical Uses', '肿瘤分期、寻找原发灶、疗效评估与复发监测。', 'Tumor staging, finding the primary site, response assessment and recurrence.'),
            ('检查流程', 'Exam Workflow', '注射示踪剂 → 等待分布 → 全身扫描 → 图像融合与报告。', 'Tracer injection → uptake → whole-body scan → fusion and report.'),
            ('常见问答', 'Common Questions', '检查前准备、辐射剂量、结果多久出具。', 'Preparation, radiation dose and turnaround time for results.'),
        ],
    },
    {
        'slug': 'pet-mri',
        'sort': 8,
        'zh': 'PET-MRI', 'en': 'PET-MRI',
        'h_zh': 'PET-MRI', 'h_en': 'PET-MRI',
        'd_zh': 'PET-MRI 把 PET 代谢显像与 MRI 高分辨率软组织成像结合，在降低辐射剂量的同时提供更丰富的功能与解剖信息，适用于脑部、盆腔及儿童肿瘤评估。',
        'd_en': 'PET-MRI combines PET metabolic imaging with high-resolution MRI soft-tissue imaging, offering richer functional and anatomical detail with lower radiation, ideal for brain, pelvic and pediatric assessments.',
        'items': [
            ('设备组成', 'Machine Components', '一体化 PET-MRI 机架、磁场屏蔽探测器与多序列 MRI 系统。', 'Integrated PET-MRI gantry, magnetically shielded detectors and multi-sequence MRI.'),
            ('工作原理', 'How It Works', '同步采集 PET 与 MRI 信号，一次检查同时获得代谢与高分辨软组织影像。', 'Simultaneous PET and MRI acquisition yields metabolic and high-resolution soft-tissue images.'),
            ('临床应用', 'Clinical Uses', '脑肿瘤、前列腺癌、妇科肿瘤及需减少辐射的儿童患者。', 'Brain tumors, prostate cancer, gynecologic tumors and pediatric patients needing less radiation.'),
            ('检查流程', 'Exam Workflow', '注射示踪剂 → MRI 多序列扫描 → 同步 PET 采集 → 融合分析。', 'Tracer injection → MRI sequences → simultaneous PET → fused analysis.'),
            ('常见问答', 'Common Questions', '与 PET-CT 的区别、检查时长、体内植入物注意事项。', 'Differences from PET-CT, exam duration and implant precautions.'),
        ],
    },
    {
        'slug': 'other',
        'sort': 9,
        'zh': '其他', 'en': 'Other',
        'h_zh': '其他设备', 'h_en': 'Other Devices',
        'd_zh': '除上述设备外，还有术中放疗、浅层 X 射线、电子线治疗、三维后装等多种技术。如果你关心的设备不在此列，欢迎在后台添加，或告诉我们你的问题。',
        'd_en': 'Beyond the devices above, there are also intraoperative radiotherapy, superficial X-ray, electron beam therapy and 3D brachytherapy. If your device is not listed, feel free to add it in the admin panel or tell us your question.',
        'items': [
            ('术中放疗', 'Intraoperative RT', '手术中直接对瘤床或残留病灶进行一次大剂量照射。', 'A single high dose to the tumor bed during surgery.'),
            ('浅层 X 射线', 'Superficial X-ray', '用于皮肤及表浅病变的低能量 X 射线治疗。', 'Low-energy X-rays for skin and superficial lesions.'),
            ('电子线治疗', 'Electron Beam', '射程浅、剂量衰减快，适合表浅肿瘤与术后追加。', 'Shallow penetration with rapid fall-off for superficial tumors and boosts.'),
            ('三维后装', '3D Brachytherapy', '基于影像重建的个体化施源器与剂量优化。', 'Image-based applicator reconstruction and individualized dose optimization.'),
            ('更多设备', 'More Devices', '在后台「界面文字」与「设备管理」中可继续添加设备。', 'Add more devices via the admin UI entries and device manager.'),
        ],
    },
]

# 导航改名（用户要求：关于 → 设备相关，分类 → 肿瘤分类）
NAV_RENAME = {
    'about': ('Equipment', '设备相关'),
    'categories': ('Oncology Categories', '肿瘤分类'),
}

# 左栏引导文案（保持显示格式，文案贴合设备主题）
INTRO = {
    'ab_title': ('Explore. Compare. Understand.\nRadiotherapy equipment, clearly explained.',
                 '了解。比较。读懂。\n放射治疗设备，一目了然。'),
    'ab_bio': ('A practical guide to the machines behind modern radiation oncology — what they are, how they work, and which questions to ask.',
               '一份关于现代放射治疗设备的实用指南：它们是什么、如何工作，以及你该问哪些问题。'),
}


def ui_entries():
    """生成要写入 ui 表的 (key, en, zh) 列表。"""
    out = []
    for k, (en, zh) in NAV_RENAME.items():
        out.append((k, en, zh))
    for k, (en, zh) in INTRO.items():
        out.append((k, en, zh))
    out.append(('dev_more', 'Read more', '查看更多'))
    out.append(('dev_points', 'Key Points', '核心要点'))
    out.append(('dev_related', 'Related Articles', '相关文章'))
    for d in DEVICES:
        slug = d['slug']
        out.append((f'dev_{slug}_h', d['h_en'], d['h_zh']))
        out.append((f'dev_{slug}_d', d['d_en'], d['d_zh']))
        for i, (zh_t, en_t, zh_b, en_b) in enumerate(d['items'], 1):
            out.append((f'dev_{slug}_{i}_t', en_t, zh_t))
            out.append((f'dev_{slug}_{i}_b', en_b, zh_b))
    return out
