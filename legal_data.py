# -*- coding: utf-8 -*-
"""法律与编辑政策页面文案（四语）。人工撰写，非机翻。"""

UPDATED = '2026-12-02'

LEGAL = {
    'privacy': {
        'zh': dict(title='隐私政策', updated_label='更新日期', sections=[
            dict(h='我们收集的信息', p=['本站为个人科普网站，不要求注册账号。订阅功能仅收集您主动填写的电子邮箱地址，用于发送更新通知。'],
                 ),
            dict(h='信息的使用', p=['您的邮箱仅用于发送本站更新，不会出售、出租或提供给第三方。您可随时通过每封邮件中的退订链接取消订阅。']),
            dict(h='Cookie 与语言偏好', p=['本站使用 Cookie 仅用于记住您的语言选择（en/zh/ru/vi），不含任何追踪或广告用途。']),
            dict(h='第三方服务', p=['本站字体通过 Google Fonts 加载，图片可能通过 Cloudflare CDN 分发；这些服务可能记录标准访问日志。本站不接入任何广告或分析追踪脚本。']),
            dict(h='联系', p=['如对我们的隐私处理有疑问，请通过首页「联系方式」中的邮箱与我们联系。']),
        ]),
        'en': dict(title='Privacy Policy', updated_label='Last updated', sections=[
            dict(h='Information we collect', p=['This is a personal education website and does not require an account. The newsletter only collects the email address you voluntarily provide, to send updates.']),
            dict(h='How we use it', p=['Your email is used only to send site updates. It is never sold, rented, or shared with third parties. You can unsubscribe at any time via the link in each email.']),
            dict(h='Cookies and language preference', p=['Cookies are used only to remember your language choice (en/zh/ru/vi). There is no tracking or advertising.']),
            dict(h='Third-party services', p=['Fonts are loaded via Google Fonts and images may be served through Cloudflare CDN; these services may keep standard access logs. No advertising or analytics trackers are used.']),
            dict(h='Contact', p=['For questions about privacy, please use the email listed under Contact on the homepage.']),
        ]),
        'ru': dict(title='Политика конфиденциальности', updated_label='Обновлено', sections=[
            dict(h='Какие данные мы собираем', p=['Это личный просветительский сайт, регистрация не требуется. Подписка собирает только адрес электронной почты, который вы указали добровольно, для рассылки обновлений.']),
            dict(h='Как мы используем данные', p=['Ваш адрес используется только для рассылки обновлений и не продаётся и не передаётся третьим лицам. Отписаться можно в любой момент по ссылке в письме.']),
            dict(h='Cookie и язык', p=['Cookie используются только для запоминания выбранного языка (en/zh/ru/vi), без отслеживания и рекламы.']),
            dict(h='Сторонние сервисы', p=['Шрифты загружаются через Google Fonts, изображения могут передаваться через Cloudflare CDN; эти сервисы могут вести стандартные логи. Рекламных и аналитических трекеров нет.']),
            dict(h='Контакты', p=['По вопросам конфиденциальности используйте адрес из раздела «Контакты» на главной странице.']),
        ]),
        'vi': dict(title='Chính sách quyền riêng tư', updated_label='Cập nhật', sections=[
            dict(h='Thông tin chúng tôi thu thập', p=['Đây là website giáo dục cá nhân, không yêu cầu đăng ký. Tính năng đăng ký chỉ thu thập địa chỉ email bạn cung cấp tự nguyện để gửi cập nhật.']),
            dict(h='Cách chúng tôi sử dụng', p=['Email của bạn chỉ dùng để gửi cập nhật, không bán, cho thuê hay chia sẻ với bên thứ ba. Bạn có thể hủy đăng ký bất kỳ lúc nào qua liên kết trong mỗi email.']),
            dict(h='Cookie và ngôn ngữ', p=['Cookie chỉ được dùng để ghi nhớ lựa chọn ngôn ngữ (en/zh/ru/vi), không có theo dõi hay quảng cáo.']),
            dict(h='Dịch vụ bên thứ ba', p=['Phông chữ tải qua Google Fonts, hình ảnh có thể qua Cloudflare CDN; các dịch vụ này có thể lưu log truy cập thông thường. Không có trình theo dõi quảng cáo hay phân tích.']),
            dict(h='Liên hệ', p=['Nếu có thắc mắc về quyền riêng tư, vui lòng dùng email trong mục Liên hệ trên trang chủ.']),
        ]),
    },
    'terms': {
        'zh': dict(title='服务条款', updated_label='更新日期', sections=[
            dict(h='内容性质', p=['本站所有内容仅供患者教育与科普参考，不构成医疗诊断、治疗建议或专业意见。']),
            dict(h='医疗免责', p=['具体诊疗方案、检查安排与护理要求，请以您的主诊医生及放疗团队意见为准。本站不对因使用本站信息而产生的任何后果负责。']),
            dict(h='内容来源', p=['肿瘤分类与部分内容参考美国癌症协会（ACS）官方目录及公开资料，经翻译整理；放疗专题整理自公开患者教育材料。']),
            dict(h='知识产权', p=['本站文字与原创配图版权归本站所有，引用请注明出处。第三方素材（如解剖图）版权归原作者。']),
            dict(h='使用限制', p=['请勿将本站内容用于商业用途或替代品正规医疗建议。']),
        ]),
        'en': dict(title='Terms of Service', updated_label='Last updated', sections=[
            dict(h='Nature of content', p=['All content on this site is for patient education and general information only. It does not constitute medical diagnosis, treatment advice, or professional opinion.']),
            dict(h='Medical disclaimer', p=['Always follow the advice of your treating physician and care team. This site is not responsible for any consequences arising from the use of its information.']),
            dict(h='Sources', p=['Cancer classifications and some content are adapted from the American Cancer Society official directory and public sources; radiotherapy topics are compiled from public patient-education materials.']),
            dict(h='Intellectual property', p=['Original text and images are copyrighted by this site; please credit when quoting. Third-party materials (e.g. anatomy images) remain the property of their authors.']),
            dict(h='Use restrictions', p=['Do not use this content for commercial purposes or as a substitute for professional medical advice.']),
        ]),
        'ru': dict(title='Условия обслуживания', updated_label='Обновлено', sections=[
            dict(h='Характер материалов', p=['Все материалы сайта предназначены только для просвещения пациентов и не являются медицинским диагнозом, рекомендацией по лечению или профессиональным мнением.']),
            dict(h='Медицинская оговорка', p=['Всегда следуйте рекомендациям вашего лечащего врача. Сайт не несёт ответственности за последствия использования информации.']),
            dict(h='Источники', p=['Классификация рака и часть материалов адаптированы из официального каталога Американского онкологического общества и открытых источников.']),
            dict(h='Интеллектуальная собственность', p=['Оригинальные тексты и изображения защищены авторским правом; при цитировании укажите источник. Права на сторонние материалы остаются у авторов.']),
            dict(h='Ограничения', p=['Не используйте материалы в коммерческих целях или вместо профессиональной медицинской консультации.']),
        ]),
        'vi': dict(title='Điều khoản dịch vụ', updated_label='Cập nhật', sections=[
            dict(h='Bản chất nội dung', p=['Tất cả nội dung chỉ dành cho giáo dục bệnh nhân và tham khảo chung, không phải chẩn đoán, tư vấn điều trị hay ý kiến chuyên môn.']),
            dict(h='Miễn trừ y tế', p=['Vui lòng làm theo hướng dẫn của bác sĩ điều trị và đội ngũ chăm sóc. Website không chịu trách nhiệm về hậu quả khi sử dụng thông tin.']),
            dict(h='Nguồn', p=['Phân loại ung thư và một số nội dung được biên soạn từ danh mục chính thức của Hiệp hội Ung thư Hoa Kỳ và các nguồn công khai.']),
            dict(h='Sở hữu trí tuệ', p=['Văn bản và hình ảnh gốc có bản quyền; vui lòng ghi nguồn khi trích dẫn. Tài liệu bên thứ ba thuộc về tác giả.']),
            dict(h='Giới hạn sử dụng', p=['Không dùng nội dung cho mục đích thương mại hoặc thay thế tư vấn y tế chuyên nghiệp.']),
        ]),
    },
    'editorial-policy': {
        'zh': dict(title='编辑准则', updated_label='更新日期', sections=[
            dict(h='内容来源', p=['肿瘤分类参考美国癌症协会（ACS）官方目录；放疗专题整理自公开的患者教育材料与专家访谈。所有内容均标注来源或参考范围。']),
            dict(h='审稿与更新', p=['内容由医学物理师审阅，定期复核更新。每篇内容的关键事实以发布时公开资料为准。']),
            dict(h='纠错', p=['如发现内容错误或过时，欢迎通过首页「联系方式」中的邮箱告知，我们将尽快核实更正。']),
            dict(h='独立性', p=['本站不接受商业赞助影响内容立场，不投放广告。']),
        ]),
        'en': dict(title='Editorial Policy', updated_label='Last updated', sections=[
            dict(h='Sources', p=['Cancer classifications reference the American Cancer Society official directory; radiotherapy topics are compiled from public patient-education materials and expert interviews. Sources are indicated where applicable.']),
            dict(h='Review and updates', p=['Content is reviewed by a medical physicist and refreshed periodically. Key facts reflect public sources at the time of publication.']),
            dict(h='Corrections', p=['If you spot an error or outdated information, please email us via Contact on the homepage; we will verify and correct it promptly.']),
            dict(h='Independence', p=['This site accepts no commercial sponsorship that influences content and displays no advertising.']),
        ]),
        'ru': dict(title='Редакционная политика', updated_label='Обновлено', sections=[
            dict(h='Источники', p=['Классификация рака основана на официальном каталоге Американского онкологического общества; темы по лучевой терапии составлены из открытых материалов и интервью экспертов.']),
            dict(h='Проверка и обновления', p=['Материалы проверяются медицинским физиком и периодически обновляются. Ключевые факты соответствуют открытым источникам на момент публикации.']),
            dict(h='Исправления', p=['Если вы заметили ошибку, напишите нам по адресу из раздела «Контакты» — мы быстро проверим и исправим.']),
            dict(h='Независимость', p=['Сайт не принимает коммерческое спонсорство, влияющее на материалы, и не показывает рекламу.']),
        ]),
        'vi': dict(title='Chính sách biên tập', updated_label='Cập nhật', sections=[
            dict(h='Nguồn', p=['Phân loại ung thư tham khảo danh mục chính thức của Hiệp hội Ung thư Hoa Kỳ; chủ đề xạ trị biên soạn từ tài liệu giáo dục bệnh nhân công khai và phỏng vấn chuyên gia.']),
            dict(h='Rà soát và cập nhật', p=['Nội dung được một chuyên gia vật lý y tế rà soát và cập nhật định kỳ. Các dữ kiện chính dựa trên nguồn công khai tại thời điểm xuất bản.']),
            dict(h='Sửa lỗi', p=['Nếu phát hiện sai sót, vui lòng email cho chúng tôi qua mục Liên hệ trên trang chủ; chúng tôi sẽ kiểm tra và sửa ngay.']),
            dict(h='Độc lập', p=['Website không nhận tài trợ thương mại ảnh hưởng đến nội dung và không hiển thị quảng cáo.']),
        ]),
    },
}
