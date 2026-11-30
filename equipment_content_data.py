# -*- coding: utf-8 -*-
"""四台设备小项目的中英双语正文种子数据（迁移时 INSERT OR IGNORE，不覆盖后台编辑）"""

ITEM_CONTENT = {
 'tomo': {
  1: (
   "螺旋断层放疗系统（TOMO）由可 360° 连续旋转的螺旋机架、二元多叶准直器、机载兆伏级 CT（MVCT）、高精度治疗床与专用计划系统组成。机架外形类似 CT，治疗头可随机架旋转并同时出束。",
   "The TomoTherapy system consists of a continuously rotating helical gantry, a binary multileaf collimator, an onboard megavoltage CT (MVCT), a precision couch and a dedicated planning system. The gantry resembles a CT scanner and delivers beam while rotating."),
  2: (
   "治疗时机架围绕患者连续旋转，治疗床同步匀速穿过机架，射线以螺旋方式从数百个角度逐层照射。二元准直器按计划快速开合，在断层方向上雕刻出与靶区高度契合的剂量分布。每次治疗前用 MVCT 扫描并与定位影像配准，自动修正摆位误差，实现自适应放疗。",
   "During treatment the gantry rotates continuously around the patient while the couch advances, delivering a helical beam from hundreds of angles. The binary collimator opens and closes rapidly to sculpt the dose layer by layer. An MVCT scan before each fraction is registered with the planning image to correct setup errors and enable adaptive radiotherapy."),
  3: (
   "TOMO 尤其适合病灶范围大、多发转移、全脑全脊髓照射以及需要全身骨髓调强的病例；对解剖结构复杂、紧邻脊髓、肝肾、肺、鼻咽、前列腺等重要器官的肿瘤，能通过精细的剂量调节保护正常组织。",
   "TOMO is especially suited to large or multiple lesions, whole-brain and whole-spine irradiation, and cases requiring marrow-sparing techniques. For complex tumors adjacent to critical organs such as the spinal cord, liver, kidney, lung or nasopharynx, it shapes dose precisely to spare normal tissue."),
  4: (
   "流程为：定位 CT → 靶区与危及器官勾画 → 螺旋调强计划设计 → 计划验证 → 首次 MVCT 校准 → 每次治疗前影像引导 → 分次照射（通常 20–40 次）→ 定期随访。",
   "Workflow: simulation CT → contouring target and organs at risk → helical IMRT planning → plan verification → first MVCT calibration → daily image guidance → fractionated delivery (typically 20–40 fractions) → regular follow-up."),
  5: (
   "与常规直线加速器相比，TOMO 采用螺旋连续出束并配备每日 MVCT 验证，剂量均匀性和适形度更高，尤其擅长大范围、多靶区病例；单次治疗时间略长，约 20–40 分钟。图像引导的作用是发现并修正每日摆位误差，可在疗程中根据肿瘤变化调整计划。",
   "Compared with conventional linacs, TOMO delivers a continuous helical beam with daily MVCT verification, offering higher conformity and homogeneity for large, multi-target cases. Each session is a little longer, about 20–40 minutes. Image guidance detects and corrects daily setup errors and allows plan adaptation as the tumor changes."),
 },
 'cyberknife': {
  1: (
   "射波刀（立体定向放射治疗机器人）由六自由度机械臂、小型 X 波段直线加速器、实时 X 射线影像追踪系统与呼吸同步模块组成。治疗头无传统机架，由机械臂精确定位。",
   "The stereotactic radiosurgery robot comprises a six-degree-of-freedom robotic arm, a compact X-band linac, real-time X-ray image guidance and a respiratory synchronization module. The treatment head has no conventional gantry and is positioned by the robot."),
  2: (
   "机械臂携带加速器从数百个非共面角度照射，实时 X 射线影像每隔几十毫秒与参考影像配准，动态追踪并修正呼吸与体位引起的靶区位移，实现亚毫米级精度。系统支持非等中心、多靶点照射，可一次治疗多个病灶。",
   "The robot positions the linac at hundreds of non-coplanar angles. Real-time X-ray images are matched to reference images every few dozen milliseconds, tracking and correcting target motion from breathing or posture to sub-millimeter accuracy. Non-isocentric, multi-target delivery treats several lesions in one session."),
  3: (
   "适用于颅内小病灶（脑转移瘤、听神经瘤、垂体瘤、脑血管畸形）、脊柱与椎体转移瘤，以及肺、肝、胰等随呼吸运动的肿瘤；也为不宜手术或拒绝手术的患者提供无创选择。",
   "Indicated for small intracranial lesions (brain metastases, vestibular schwannoma, pituitary adenoma, AVM), spinal and vertebral metastases, and moving targets in the lung, liver and pancreas. It offers a non-invasive option for patients unfit for or declining surgery."),
  4: (
   "流程为：CT/MRI 影像定位 → 靶区勾画 → 机器人路径与剂量计划 → 呼吸同步建模（如需要）→ 分次照射（多为 1–5 次，常见 3 次）→ 影像与临床随访。",
   "Workflow: CT/MRI simulation → contouring → robot path and dose planning → respiratory synchronization modeling if needed → fractionated delivery (usually 1–5 fractions, commonly 3) → imaging and clinical follow-up."),
  5: (
   "部分胸腹部病灶需植入金质标记以帮助追踪，头颈部常可直接利用骨骼结构追踪；疗程通常 1–5 次，无需住院。与伽马刀相比，射波刀可治疗全身多部位、可分次、无需刚性头架，并具备实时运动追踪能力。",
   "Some thoracic or abdominal lesions require implanted fiducial markers for tracking, while head-and-neck targets can often be tracked by bony anatomy. Treatment is usually 1–5 outpatient fractions. Compared with Gamma Knife, it treats multiple body sites, can be fractionated, needs no rigid head frame, and provides real-time motion tracking."),
 },
 'zap-x': {
  1: (
   "ZAP-X（火星舟）由球形自屏蔽治疗头、三轴陀螺旋转机架、内置直线加速器、影像引导系统与治疗床组成。它采用 X 射线而非钴-60 放射源，无放射源衰变与更换问题。",
   "ZAP-X comprises a spherical self-shielded treatment head, a three-axis gyroscopic gantry, an integrated linac, image guidance and a couch. It uses X-rays instead of a cobalt-60 source, avoiding source decay and replacement."),
  2: (
   "治疗头绕患者进行多轴旋转，射线从数百个非共面角度聚焦于颅内靶点。独特的自屏蔽设计（球壳屏蔽、主准直与次级准直）大幅降低漏射与散射，无需传统厚重混凝土机房；配备 4 mm 窄射束与高剂量率，保护健康脑组织。",
   "The treatment head rotates on multiple axes, focusing beams from hundreds of non-coplanar angles onto the intracranial target. Its self-shielding design (spherical shell, primary and secondary collimation) greatly reduces leakage and scatter, removing the need for a heavy concrete bunker. A 4 mm beam and high dose rate help spare healthy brain tissue."),
  3: (
   "适用于颅内转移瘤（尤其多发）、良性脑肿瘤（听神经瘤、脑膜瘤）、脑血管畸形及颅底、上段脊柱病灶；无需穿刺头架、无创门诊治疗，适合高龄、深部或术后复发患者。",
   "Indicated for intracranial metastases (especially multiple), benign brain tumors (vestibular schwannoma, meningioma), vascular malformations and skull-base or upper cervical lesions. It enables frameless, non-invasive outpatient treatment for elderly patients, deep-seated or recurrent tumors."),
  4: (
   "流程为：MRI/CT 定位 → 靶区勾画 → 球面聚焦计划设计 → 影像引导校准 → 无框架或轻框架分次照射 → 随访。多数患者单次或少数几次即可完成。",
   "Workflow: MRI/CT simulation → contouring → spherical focusing plan → image-guided alignment → frameless or light-frame fractionated delivery → follow-up. Most patients complete treatment in one or a few sessions."),
  5: (
   "与伽马刀相比，ZAP-X 使用直线加速器而非钴源，无需定期换源；自带屏蔽，不需要专用厚重机房；无需刚性头架，舒适度更高。治疗在普通机房即可完成，患者全程清醒、创伤小。",
   "Unlike Gamma Knife, ZAP-X uses a linac instead of cobalt sources and needs no source exchange. Its self-shielding removes the need for a dedicated bunker, and no rigid head frame is required, improving comfort. Treatment is performed in an ordinary room with the patient awake and minimally invasive."),
 },
 'proton': {
  1: (
   "质子重离子治疗系统由离子源、回旋加速器与同步加速器、束流输运线、旋转机架及治疗终端组成。质子、重离子与硼中子俘获治疗等构成了离子放疗的技术体系。",
   "A proton and heavy-ion therapy system consists of an ion source, cyclotron and synchrotron, beam transport lines, rotating gantries and treatment rooms. Protons, heavy ions and boron neutron capture therapy together form the technical system of ion radiotherapy."),
  2: (
   "质子、碳离子等带电粒子进入人体后，能量沿射程逐渐释放，在射程末端形成“布拉格峰”后迅速衰减归零。通过调节能量将峰值精准置于肿瘤处，实现“定点爆破”：肿瘤前方正常组织受量低，肿瘤后方几乎无剂量。碳离子的相对生物学效应更高，更易造成 DNA 双链断裂。",
   "Charged particles such as protons and carbon ions release energy gradually along their path and deposit a peak at the end of range (the Bragg peak) before stopping sharply. By tuning energy, the peak is placed inside the tumor: entrance dose is low and dose beyond the target is nearly zero. Carbon ions have a higher relative biological effect and cause more DNA double-strand breaks."),
  3: (
   "尤其适用于儿童肿瘤（保护发育组织、降低远期第二肿瘤风险）、邻近脑干、脊髓、眼、心脏等重要器官的肿瘤、颅底脊索瘤与软骨肉瘤，以及对常规放疗不敏感或治疗后复发的实体瘤。",
   "Particularly valuable for pediatric tumors (sparing developing tissue and reducing second cancers), tumors near critical organs such as brainstem, spinal cord, eye and heart, skull-base chordoma and chondrosarcoma, and radio-resistant or recurrent solid tumors."),
  4: (
   "流程为：定位 CT（常融合 MRI）→ 靶区与危及器官勾画 → 射程与剂量计划（含相对生物学效应加权）→ 影像验证 → 分次照射（质子通常 20–30 次，重离子分次更少）→ 长期随访。",
   "Workflow: simulation CT (often fused with MRI) → contouring target and organs at risk → range and dose planning with RBE weighting → image verification → fractionated delivery (protons typically 20–30 fractions, carbon ions fewer) → long-term follow-up."),
  5: (
   "与常规 X 射线（光子）放疗相比，质子重离子利用布拉格峰显著减少肿瘤后方剂量，正常组织受量更低、副作用更小；但因设备昂贵、资源有限，治疗费用较高，需由专业团队评估适应证与可及性。",
   "Compared with conventional photon radiotherapy, protons and carbon ions use the Bragg peak to eliminate exit dose, lowering normal-tissue exposure and side effects. Equipment is costly and access limited, so treatment is more expensive and indications should be assessed by a specialist team."),
 },
}

DEFAULT_IMAGES = {
    'linac': '/static/img/equipment/linac.webp',
    'tomo': '/static/img/equipment/tomo.webp',
    'cyberknife': '/static/img/equipment/cyberknife.webp',
    'gamma-knife': '/static/img/equipment/gamma-knife.webp',
    'brachytherapy': '/static/img/equipment/brachytherapy.webp',
    'zap-x': '/static/img/equipment/zap-x.webp',
    'proton': '/static/img/equipment/proton.webp',
    'pet-ct': '/static/img/equipment/pet-ct.webp',
    'pet-mri': '/static/img/equipment/pet-mri.webp',
}
