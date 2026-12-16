# -*- coding: utf-8 -*-
"""Perspective — 动态博客 CMS（Flask + SQLite）
前台复刻 perspective-template.framer.website，后台可管理：文章/分类/栏目文案/界面词条/多语言/订阅者。
运行: python run.py  (waitress, 0.0.0.0:8090)"""
import os, re, json, sqlite3, hashlib, secrets, datetime, uuid
from datetime import date, timedelta as _td
from flask import (Flask, g, request, session, redirect, url_for, render_template,
                   abort, flash, jsonify)
from werkzeug.security import generate_password_hash, check_password_hash
from markupsafe import Markup, escape
from equipment_data import DEVICES, ui_entries, NAV_RENAME, INTRO
from equipment_content_data import ITEM_CONTENT, DEFAULT_IMAGES
from cancer_types_data import SYSTEMS as CANCER_SYSTEMS
from cancer_content_data import CANCER_CONTENT
from rt_content_data import RT_POSTS, RT_FAQS, RT_FAQS_I18N, RT_IMG
from legal_data import LEGAL, UPDATED as LEGAL_UPDATED

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.path.join(BASE, 'perspective.db')
STATIC_IMG = os.path.join(BASE, 'static', 'img')
DEFAULT_LANG = 'en'
app = Flask(__name__)
app.secret_key = secrets.token_hex(16)
app.config['TEMPLATES_AUTO_RELOAD'] = True  # 模板改动即时生效（无需反复重启服务）
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB，支持视频上传
UPLOAD_VIDEO = os.path.join(BASE, 'static', 'uploads', 'videos')
os.makedirs(UPLOAD_VIDEO, exist_ok=True)
ALLOWED_VIDEO_EXT = {'.mp4', '.webm', '.mov', '.m4v', '.ogv'}

@app.template_filter('mediaurl')
def mediaurl(path):
    """V12.2：媒体 CDN 前缀——后台配置 media_base_url（Cloudflare R2/Pages 域名）后，
    /static/img 与 /static/uploads 下的图片/视频改由 CDN 域名提供（解决国内访问
    GitHub 不稳定问题）。未配置时返回原路径（本地服务）。"""
    if not path:
        return path
    try:
        base = (db().execute("SELECT value FROM settings WHERE key='media_base_url' AND lang=?",
                             (DEFAULT_LANG,)).fetchone() or {'value': ''})['value'] or ''
    except Exception:
        base = ''
    if base and path.startswith('/static/'):
        return base.rstrip('/') + path
    return path


def _home_cdn():
    """自我介绍视频/字幕专属 CDN 前缀（如 Cloudflare），独立于 media_base_url。
    留空则走本地/mediaurl。这样自我介绍视频可单独放 Cloudflare，其他视频仍走 GitHub。"""
    try:
        row = db().execute("SELECT value FROM settings WHERE key='home_video_cdn' AND lang=?",
                           (DEFAULT_LANG,)).fetchone()
        return (row['value'] or '').strip().rstrip('/') if row else ''
    except Exception:
        return ''


def home_video_src():
    """首页自我介绍视频地址：完整 URL 直接用；否则优先专属 CDN，再退回 mediaurl。"""
    v = s('home_video') or ''
    if not v:
        return ''
    if v.startswith('http'):
        return v
    cdn = _home_cdn()
    if cdn and v.startswith('/static/'):
        return cdn + v
    return mediaurl(v)


def home_sub_src(lang_code):
    """自我介绍视频字幕：跟随专属 CDN 前缀，否则走 mediaurl（本地）。"""
    path = f'/static/subtitles/intro-{lang_code}.vtt'
    cdn = _home_cdn()
    if cdn:
        return cdn + path
    return mediaurl(path)


def video_rows(limit=None):
    """视频列表（普通短视频，走 GitHub media_base_url）。返回含四语标题/说明的行。"""
    q = "SELECT * FROM videos WHERE active=1 ORDER BY sort, id"
    if limit:
        q += f" LIMIT {int(limit)}"
    rows = db().execute(q).fetchall()
    L = cur_lang()
    out = []
    for r in rows:
        i = db().execute('SELECT title,descr FROM video_i18n WHERE video_id=? AND lang=?', (r['id'], L)).fetchone()
        if not i:
            i = db().execute('SELECT title,descr FROM video_i18n WHERE video_id=? AND lang=?',
                             (r['id'], DEFAULT_LANG)).fetchone()
        src = r['file']
        out.append(dict(id=r['id'], file=r['file'], duration=r['duration'] or '',
                        src=src if src.startswith('http') else mediaurl(src),
                        title=(i['title'] if i else ''), descr=(i['descr'] if i else '')))
    return out


# ---------------------------------------------------------------- DB
def db():
    if 'db' not in g:
        g.db = sqlite3.connect(DB)
        g.db.row_factory = sqlite3.Row
        g.db.execute('PRAGMA foreign_keys=ON')
    return g.db

@app.teardown_appcontext
def _close(exc):
    d = g.pop('db', None)
    if d: d.close()

SCHEMA = """
CREATE TABLE IF NOT EXISTS languages(code TEXT PRIMARY KEY, name TEXT NOT NULL, active INTEGER DEFAULT 1, sort INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS settings(key TEXT NOT NULL, lang TEXT NOT NULL, value TEXT, PRIMARY KEY(key, lang));
CREATE TABLE IF NOT EXISTS ui(key TEXT NOT NULL, lang TEXT NOT NULL, text TEXT, PRIMARY KEY(key, lang));
CREATE TABLE IF NOT EXISTS categories(id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT UNIQUE NOT NULL, image TEXT, sort INTEGER DEFAULT 0, active INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS category_i18n(cat_id INTEGER NOT NULL, lang TEXT NOT NULL, name TEXT, descr TEXT, PRIMARY KEY(cat_id, lang));
CREATE TABLE IF NOT EXISTS posts(id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT UNIQUE NOT NULL, date TEXT, category_id INTEGER, image TEXT,
    featured INTEGER DEFAULT 0, author TEXT, read_min INTEGER DEFAULT 1, sort INTEGER DEFAULT 0, active INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS post_i18n(post_id INTEGER NOT NULL, lang TEXT NOT NULL, title TEXT, excerpt TEXT, body TEXT, PRIMARY KEY(post_id, lang));
CREATE TABLE IF NOT EXISTS subscribers(id INTEGER PRIMARY KEY AUTOINCREMENT, email TEXT, ts TEXT);
CREATE TABLE IF NOT EXISTS devices(id INTEGER PRIMARY KEY AUTOINCREMENT, slug TEXT UNIQUE NOT NULL, image TEXT, sort INTEGER DEFAULT 0, active INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS device_i18n(device_id INTEGER NOT NULL, lang TEXT NOT NULL, name TEXT, descr TEXT, PRIMARY KEY(device_id,lang));
CREATE TABLE IF NOT EXISTS device_posts(device_id INTEGER NOT NULL, post_id INTEGER NOT NULL, sort INTEGER DEFAULT 0, PRIMARY KEY(device_id,post_id));
CREATE TABLE IF NOT EXISTS device_items(device_slug TEXT NOT NULL, item_no INTEGER NOT NULL, lang TEXT NOT NULL, body TEXT, PRIMARY KEY(device_slug,item_no,lang));
CREATE TABLE IF NOT EXISTS device_item_posts(device_slug TEXT NOT NULL, item_no INTEGER NOT NULL, post_id INTEGER NOT NULL, sort INTEGER DEFAULT 0, PRIMARY KEY(device_slug,item_no,post_id));
CREATE TABLE IF NOT EXISTS text_styles(key TEXT NOT NULL, lang TEXT NOT NULL, font TEXT DEFAULT '', color TEXT DEFAULT '', size TEXT DEFAULT '', PRIMARY KEY(key,lang));
CREATE TABLE IF NOT EXISTS cancer_types(slug TEXT PRIMARY KEY, system_slug TEXT NOT NULL, sort INTEGER DEFAULT 0, name_zh TEXT, name_en TEXT, blurb_zh TEXT, blurb_en TEXT, body_zh TEXT DEFAULT '', body_en TEXT DEFAULT '');
CREATE TABLE IF NOT EXISTS videos(id INTEGER PRIMARY KEY AUTOINCREMENT, file TEXT NOT NULL, duration TEXT DEFAULT '', thumb TEXT DEFAULT '', sort INTEGER DEFAULT 0, active INTEGER DEFAULT 1);
CREATE TABLE IF NOT EXISTS video_i18n(video_id INTEGER NOT NULL, lang TEXT NOT NULL, title TEXT, descr TEXT, PRIMARY KEY(video_id, lang));
"""

MONTHS = {m: i+1 for i, m in enumerate(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])}

def clean_body(md):
    """把抓下来的 markdown 洗成纯段落列表"""
    drop_pat = re.compile(r'^(#|URL:|Photo by|by:|!\[Image|Share|←|→|\||Simplicity never)')
    drop_exact = {'Jorn Zik', 'Framer Power User'}
    paras, cur = [], []
    for ln in md.splitlines():
        s = ln.strip()
        if not s:
            if cur: paras.append(' '.join(cur)); cur = []
            continue
        if drop_pat.match(s) or s in drop_exact or re.match(r'^[A-Za-z0-9 .\'-]{0,20}never goes out of style', s):
            continue
        s = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', s).strip()
        if not s or drop_pat.match(s): continue
        cur.append(s)
    if cur: paras.append(' '.join(cur))
    return [p for p in paras if len(p) > 20][:10]

def seed():
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)
    cur = con.cursor()
    if cur.execute('SELECT COUNT(*) FROM posts').fetchone()[0] > 0:
        con.close(); return
    raw = json.load(open(os.path.join(BASE, 'seed_raw.json'), encoding='utf-8'))
    # languages
    cur.executemany('INSERT INTO languages VALUES(?,?,?,?)', [
        ('en', 'English', 1, 0), ('zh', '中文', 1, 1)])
    # categories
    cats = [
        ('inspiration', 'Inspiration', 'Beautiful websites to fuel your next creative breakthrough.',
         '灵感', '点燃下一次创作突破的美好网站与设计灵感。'),
        ('news', 'News', 'The latest Framer updates, features, and community news.',
         '动态', 'Framer 最新更新、新功能与社区资讯。'),
        ('tutorials', 'Tutorials', 'Step-by-step guides to help you build better, faster.',
         '教程', '手把手教程，帮你更快更好地搭建网站。'),
        ('product', 'Product', 'Deep dives into Framer features, with an eye for practical craft.',
         '产品', '深入拆解 Framer 功能，着眼实操与工艺。'),
        ('templates', 'Templates', 'Ready-made starting points, reviewed and remixed.',
         '模板', '现成起步模板，点评与二次创作。'),
        ('showcase', 'Showcase', 'Exceptional Framer websites and projects from the community.',
         '展示', '来自社区的出色 Framer 网站与项目。'),
    ]
    cat_ids = {}
    for i, (slug, en_n, en_d, zh_n, zh_d) in enumerate(cats):
        cur.execute('INSERT INTO categories(slug, sort) VALUES(?,?)', (slug, i))
        cid = cur.lastrowid; cat_ids[slug] = cid
        cur.execute('INSERT INTO category_i18n VALUES(?,?,?,?)', (cid, 'en', en_n, en_d))
        cur.execute('INSERT INTO category_i18n VALUES(?,?,?,?)', (cid, 'zh', zh_n, zh_d))
    # posts
    zh_titles = {
        'from-blank-canvas-to-brilliant-homepage-a-framer-design-ritual': ('从空白画布到出彩首页：一套 Framer 设计仪式', '一套可重复的设计仪式，帮你从空白页一路走到令人眼前一亮的首页。'),
        'cms-without-the-chaos-a-cleaner-blog-workflow-in-framer': ('不混乱的 CMS：Framer 博客的清爽工作流', '把博客内容管理理顺：字段、列表、详情页，各司其职不打架。'),
        'the-art-of-the-almost-invisible-animation': ('近乎隐形的动画艺术', '最好的动效是让人感觉不到、却让一切更顺手的动效。'),
        'build-once-bend-everywhere-component-thinking-for-creators': ('一次搭建，处处适配：创作者的组件思维', '用组件思维搭页面，改一处而动全身。'),
        'how-to-make-a-fast-website-feel-even-faster': ('如何让快的网站感觉更快', '感知速度来自设计选择：让快的站点显得更快、更清晰、更跟手。'),
        'portfolio-pages-that-show-the-work-not-just-the-workaround': ('作品集要展示作品本身，而不是绕路过程', '讲清结果、过程与证据，让手艺自己说话。'),
        'how-to-make-responsive-layouts-feel-intentional': ('响应式布局如何显得"有意为之"', '让桌面、平板、手机三端都像专门设计过，而不是被压扁。'),
        'cms-collections-that-scale-with-your-ideas': ('能随想法一起长大的 CMS 集合', '更好的字段、列表、详情页与结构，让内容体系随业务成长。'),
        'little-seo-wins-hidden-in-plain-sight': ('藏在眼皮底下的 SEO 小胜利', '标题、正文标题、链接、slug、图片描述里的小改动，让页面更易被理解。'),
        'when-to-use-cms-and-when-to-keep-it-simple': ('什么时候该用 CMS，什么时候保持简单', '实用的判断标准：CMS 值得用吗？还是静态区块更干净？'),
        'what-i-learned-from-rebuilding-a-website-in-framer': ('用 Framer 重建网站后我学到的', '从旧站吸取经验，为未来的修改建立更强的系统。'),
        'the-gentle-guide-to-publishing-your-first-framer-site': ('温柔版 Framer 首次发布指南', '给新手的第一次发布指南：先上线一个清晰可用的站，再根据反馈迭代。'),
    }
    order = []
    seen = set()
    for p in raw['posts']:
        slug = p['href'].split('/')[-1]
        if slug in seen: continue
        seen.add(slug); order.append(p)
    for idx, p in enumerate(order):
        slug = p['href'].split('/')[-1]
        text = p['text']
        m = re.search(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+(\d+)\s+(\d{4})', text)
        date = f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}" if m else '2026-06-30'
        cm = re.search(r'/\s*([A-Za-z]+)\s*/\s*\d+\s*min', text)
        cat = cm.group(1).lower() if cm else 'inspiration'
        cid = cat_ids.get(cat, cat_ids['inspiration'])
        img = f"/static/img/{slug}.webp"
        featured = 1 if idx < 4 else 0
        cur.execute('INSERT INTO posts(slug,date,category_id,image,featured,author,read_min,sort) VALUES(?,?,?,?,?,?,?,?)',
                    (slug, date, cid, img, featured, 'Jorn Zik', 1, -idx))
        pid = cur.lastrowid
        body_paras = clean_body(raw['bodies'].get(slug, ''))
        body_en = '\n\n'.join(body_paras) if body_paras else p['text']
        zh_t, zh_e = zh_titles.get(slug, (p['text'][:40], p['text'][:80]))
        cur.execute('INSERT INTO post_i18n VALUES(?,?,?,?,?)', (pid, 'en', text.split('\n')[0] if '\n' in text else p['text'][:60], p['text'], body_en))
        # en title: first line of card text is date line; use slug-derived fallback below
        cur.execute('UPDATE post_i18n SET title=? WHERE post_id=? AND lang=?', (guess_title(text), pid, 'en'))
        cur.execute('INSERT INTO post_i18n VALUES(?,?,?,?,?)', (pid, 'zh', zh_t, zh_e, body_en))
    # settings & ui
    S = {
        'logo_text': ('Perspective', 'Perspective'),
        'logo_sub': ('Blog Template', '博客模板'),
        'bio_heading': ("Hey! I’m Jorn.\nI build cool things in Framer, and I love it.", '嗨，我是 Jorn。\n我在 Framer 里造很酷的东西，而且我热爱它。'),
        'bio_text': ('I also write fun and interesting articles about Framer and how to get the absolute best out of it. If you’re into “wait, Framer can do that?” This blog is for you.',
                     '我也写关于 Framer 的有趣文章，教你把它用到极致。如果你也常发出"等等，Framer 还能这么用？"的感叹，这个博客就是为你准备的。'),
        'avatar': ('/static/img/avatar.webp', '/static/img/avatar.webp'),
        'nl_heading': ('Get exclusive insights before everyone else. Join the list.', '抢先获得独家洞察。加入订阅列表。'),
        'nl_hint': ('Only the good stuff. One click if you ever want out.', '只发干货，一键即可退订。'),
        'footer_text': ('Built for Framer creators, designers, and anyone who loves building better websites super fast.',
                        '为 Framer 创作者、设计师，以及所有热爱快速搭出更好网站的人而建。'),
        'about_heading': ('About Perspective', '关于 Perspective'),
        'about_body': ('Perspective is a minimal, editorial-style blog template. This deployment runs on Flask + SQLite with a full admin panel and multi-language content.',
                       'Perspective 是一款极简编辑风博客模板。本部署基于 Flask + SQLite，自带完整后台管理与多语言内容。'),
    }
    for k, (en, zh) in S.items():
        cur.execute('INSERT INTO settings VALUES(?,?,?)', (k, 'en', en))
        cur.execute('INSERT INTO settings VALUES(?,?,?)', (k, 'zh', zh))
    cur.execute('INSERT INTO settings VALUES(?,?,?)', ('admin_pass', '-', generate_password_hash('perspective2026')))
    UI = {
        'search': ('Search', '搜索'), 'menu': ('Menu', '菜单'), 'view_all': ('View all', '查看全部'),
        'featured': ('Featured Stories', '精选文章'), 'recent': ('Recent Stories', '最近更新'),
        'categories': ('Categories', '分类'), 'subscribe': ('Subscribe', '订阅'),
        'email_ph': ('Your email', '你的邮箱'), 'by': ('by:', '作者:'), 'read': ('min read', '分钟阅读'),
        'rights': ('All Rights Reserved', '版权所有'), 'privacy': ('Privacy Policy', '隐私政策'),
        'terms': ('Terms of Service', '服务条款'), 'home': ('Home', '首页'), 'about': ('About', '关于'),
        'contact': ('Contact', '联系'), 'blog': ('Blog', '博客'), 'back': ('Back', '返回'),
        'all_posts': ('All Stories', '全部文章'), 'posts_in': ('Posts in', '分类'),
        'sub_ok': ('Thanks! You are on the list.', '感谢！你已加入订阅列表。'),
        'sub_bad': ('Please enter a valid email.', '请输入有效邮箱。'),
        'no_posts': ('No posts yet.', '还没有文章。'), 'search_results': ('Search results', '搜索结果'),
        'search_for': ('Results for', '搜索'), 'lang': ('Language', '语言'),
        'equipment': ('Equipment', '设备'),
        'equipment_lead': ('Precision radiotherapy devices, explained.', '常用放射治疗设备一览：从直线加速器到质子重离子，点击查看各类设备与相关文章。'),
        'equipment_related': ('Related articles', '相关文章'),
        'equipment_photo_ph': ('Device photo', '设备图片（后台上传）'),
        'videos': ('Videos', '视频'), 'all_videos': ('All Videos', '全部视频'),
        'more_videos': ('More videos', '更多视频'), 'no_videos': ('No videos yet.', '暂无视频。'),
        'watch': ('Watch', '观看'), 'video_intro': ('Self-introduction', '自我介绍'),
        'video_clips': ('More clips', '更多片段'),
    }
    for k, (en, zh) in UI.items():
        cur.execute('INSERT INTO ui VALUES(?,?,?)', (k, 'en', en))
        cur.execute('INSERT INTO ui VALUES(?,?,?)', (k, 'zh', zh))
    con.commit(); con.close()

def guess_title(card_text):
    """从卡片文本里猜英文标题：日期行之后、'by:' 之前的最长行"""
    lines = [l.strip() for l in card_text.split('\n') if l.strip()]
    cands = []
    for l in lines:
        if re.match(r'^(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\b', l): continue
        if l.startswith('by:'): break
        cands.append(l)
    return max(cands, key=len) if cands else card_text[:60]

# ---------------------------------------------------------------- i18n helpers
def active_langs():
    rows = db().execute('SELECT * FROM languages WHERE active=1 ORDER BY sort').fetchall()
    return rows or [{'code': 'en', 'name': 'English'}]

def cur_lang():
    want = request.args.get('lang') or request.cookies.get('lang') or DEFAULT_LANG
    codes = [r['code'] for r in active_langs()]
    return want if want in codes else (codes[0] if codes else 'en')

def t(key):
    L = cur_lang()
    row = db().execute('SELECT text FROM ui WHERE key=? AND lang=?', (key, L)).fetchone()
    if not row:
        row = db().execute('SELECT text FROM ui WHERE key=? AND lang=?', (key, DEFAULT_LANG)).fetchone()
    return row['text'] if row else key

def s(key):
    L = cur_lang()
    row = db().execute('SELECT value FROM settings WHERE key=? AND lang=?', (key, L)).fetchone()
    if not row:
        row = db().execute('SELECT value FROM settings WHERE key=? AND lang=?', (key, DEFAULT_LANG)).fetchone()
    return row['value'] if row else ''


def site_url():
    """对外域名：优先环境变量 SITE_URL，其次后台设置 site_url，最后请求域名。
    上线后设置 SITE_URL=https://your-domain.com 即可让 canonical/OG/sitemap 全部生效。"""
    env = (os.environ.get('SITE_URL') or '').strip()
    if env:
        return env.rstrip('/')
    try:
        row = db().execute("SELECT value FROM settings WHERE key='site_url' AND lang=?",
                           (DEFAULT_LANG,)).fetchone()
        if row and (row['value'] or '').strip():
            return row['value'].strip().rstrip('/')
    except Exception:
        pass
    return request.host_url.rstrip('/')

# ---- 文案样式：字体/颜色/大小（空=默认，跟随主题 CSS）----
FONT_OPTIONS = [
    ('', '默认（跟随主题）'),
    ('song', '宋体 SimSun'),
    ('hei', '黑体 / 微软雅黑'),
    ('kai', '楷体 KaiTi'),
    ('fang', '仿宋 FangSong'),
    ('georgia', 'Georgia（英文衬线）'),
    ('times', 'Times New Roman'),
    ('arial', 'Arial（英文无衬线）'),
    ('mono', '等宽 Consolas'),
]
FONT_CSS = {
    'song': '"SimSun","Songti SC",serif',
    'hei': '"Microsoft YaHei","PingFang SC",sans-serif',
    'kai': '"KaiTi","STKaiti",serif',
    'fang': '"FangSong","STFangsong",serif',
    'georgia': 'Georgia,serif',
    'times': '"Times New Roman",serif',
    'arial': 'Arial,sans-serif',
    'mono': 'Consolas,"Courier New",monospace',
}
TEXT_KEYS = ['logo_text', 'logo_sub', 'bio_heading', 'bio_text', 'nl_heading', 'nl_hint',
             'footer_text', 'about_heading', 'about_body']
FIELD_LABELS = {
    'logo_text': '站名 Logo', 'logo_sub': '站名副标题', 'bio_heading': '个人简介大标题',
    'bio_text': '个人简介正文', 'avatar': '头像图片', 'nl_heading': '订阅区标题',
    'nl_hint': '订阅区提示', 'footer_text': '页脚文字', 'about_heading': '关于页标题',
    'about_body': '关于页正文', 'author_name': '作者姓名', 'author_title': '作者职称',
    'author_org': '医院/科室', 'author_cred': '资历说明',
    'site_url': '对外域名（如 https://example.com，留空则用访问域名）',
    'contact_phone': '联系电话（如 86-19060250784）',
    'home_video': '首页视频地址（全语言共用）', 'home_video_title': '首页视频标题',
    'home_video_desc': '首页视频说明',
    'home_video_cdn': '自我介绍视频专属 CDN 前缀（如 https://xxx.pages.dev，留空=本地/GitHub）',
}

def sstyle(key):
    """返回某文案字段的内联 style 字符串；白名单净化，防注入。"""
    L = cur_lang()
    row = db().execute('SELECT font,color,size FROM text_styles WHERE key=? AND lang=?', (key, L)).fetchone()
    if not row:
        row = db().execute('SELECT font,color,size FROM text_styles WHERE key=? AND lang=?', (key, DEFAULT_LANG)).fetchone()
    if not row:
        return ''
    parts = []
    f = (row['font'] or '').strip()
    if f in FONT_CSS:
        parts.append('font-family:' + FONT_CSS[f])
    c = (row['color'] or '').strip()
    if re.fullmatch(r'#[0-9a-fA-F]{6}', c):
        parts.append('color:' + c)
    sz = (row['size'] or '').strip()
    if re.fullmatch(r'\d{1,3}', sz) and 8 <= int(sz) <= 200:
        parts.append('font-size:' + sz + 'px')
    return ';'.join(parts)

def post_i18n_row(pid):
    L = cur_lang()
    row = db().execute('SELECT * FROM post_i18n WHERE post_id=? AND lang=?', (pid, L)).fetchone()
    if not row:
        row = db().execute('SELECT * FROM post_i18n WHERE post_id=? AND lang=?', (pid, DEFAULT_LANG)).fetchone()
    return row

def ct_name(t, L):
    """癌种名称按语言取列（ru/vi 缺失时回退英文）。"""
    if L == 'zh': return t['name_zh'] or t['name_en'] or t['slug']
    if L == 'ru': return t['name_ru'] or t['name_en'] or t['name_zh'] or t['slug']
    if L == 'vi': return t['name_vi'] or t['name_en'] or t['name_zh'] or t['slug']
    return t['name_en'] or t['name_zh'] or t['slug']

def ct_blurb(t, L):
    if L == 'zh': return t['blurb_zh'] or t['blurb_en'] or ''
    if L == 'ru': return t['blurb_ru'] or t['blurb_en'] or t['blurb_zh'] or ''
    if L == 'vi': return t['blurb_vi'] or t['blurb_en'] or t['blurb_zh'] or ''
    return t['blurb_en'] or t['blurb_zh'] or ''

def ct_body(t, L):
    if L == 'zh': return t['body_zh'] or t['body_en'] or ''
    if L == 'ru': return t['body_ru'] or t['body_en'] or t['body_zh'] or ''
    if L == 'vi': return t['body_vi'] or t['body_en'] or t['body_zh'] or ''
    return t['body_en'] or t['body_zh'] or ''

def cat_i18n_row(cid):
    L = cur_lang()
    row = db().execute('SELECT * FROM category_i18n WHERE cat_id=? AND lang=?', (cid, L)).fetchone()
    if not row:
        row = db().execute('SELECT * FROM category_i18n WHERE cat_id=? AND lang=?', (cid, DEFAULT_LANG)).fetchone()
    return row

def device_i18n_row(did):
    L = cur_lang()
    row = db().execute('SELECT * FROM device_i18n WHERE device_id=? AND lang=?', (did, L)).fetchone()
    if not row:
        row = db().execute('SELECT * FROM device_i18n WHERE device_id=? AND lang=?', (did, DEFAULT_LANG)).fetchone()
    return row

def fmt_date(dstr):
    try:
        d = datetime.date.fromisoformat(dstr)
    except Exception:
        return dstr
    if cur_lang() == 'zh':
        return f"{d.year} 年 {d.month} 月 {d.day} 日"
    return f"{['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][d.month-1]} {d.day} {d.year}"

def date_parts(dstr):
    try:
        d = datetime.date.fromisoformat(dstr)
        mon = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'][d.month-1]
        return mon, str(d.day)
    except Exception:
        return '', dstr

@app.context_processor
def inject():
    return dict(t=t, s=s, sstyle=sstyle, lang=cur_lang(), langs=active_langs(),
                fmt_date=fmt_date, date_parts=date_parts, now_year=date.today().year,
                site_url=site_url(), FONT_OPTIONS=FONT_OPTIONS, FIELD_LABELS=FIELD_LABELS,
                home_video_src=home_video_src, home_sub_src=home_sub_src, video_rows=video_rows)

# ---------------------------------------------------------------- front
def post_cards(where='1=1', params=(), limit=None, featured_only=False):
    q = f"""SELECT p.* FROM posts p WHERE {where} AND p.active=1
            {'AND p.featured=1' if featured_only else ''}
            ORDER BY p.date DESC, p.sort DESC {f'LIMIT {limit}' if limit else ''}"""
    rows = db().execute(q, params).fetchall()
    out = []
    for r in rows:
        i18 = post_i18n_row(r['id'])
        c = db().execute('SELECT * FROM categories WHERE id=?', (r['category_id'],)).fetchone()
        ci = cat_i18n_row(r['category_id']) if c else None
        img = r['image'] or ''
        thumb = re.sub(r'\.(png|jpe?g|webp)$', '_thumb.webp', img, flags=re.I) if img else ''
        out.append(dict(post=r, title=i18['title'] if i18 else r['slug'], excerpt=i18['excerpt'] if i18 else '',
                        cat_name=(ci['name'] if ci else ''), cat_slug=(c['slug'] if c else ''),
                        cat_id=r['category_id'], thumb=thumb))
    return out

@app.context_processor
def inject_cards():
    return {}


def _rowval(row, key, default=''):
    """sqlite3.Row 安全取值。"""
    try:
        v = row[key] if row is not None else None
        return v if v else default
    except Exception:
        return default


@app.context_processor
def inject_meta_desc():
    """V3.4：按路径生成 SEO meta description（修复体检发现的 246 页缺 description）。"""
    L = cur_lang()
    path = request.path.rstrip('/') or '/'
    desc = ''
    try:
        if path == '/':
            desc = {
                'zh': '放疗物理师于长春的患者科普：放疗原理、治疗流程、副作用管理与常见误区。',
                'en': 'Patient education from a medical physicist in Changchun: how radiotherapy works, treatment steps, side-effect care and common myths.',
                'ru': 'Образование пациентов от медицинского физика из Чанчуня: принципы лучевой терапии, этапы лечения, побочные эффекты и заблуждения.',
                'vi': 'Giáo dục bệnh nhân từ chuyên gia vật lý y tế tại Trường Xuân: nguyên lý xạ trị, quy trình, chăm sóc tác dụng phụ và hiểu lầm thường gặp.',
            }.get(L, '') or s('logo_sub') or ''
        elif path.startswith('/blog/'):
            pid = db().execute('SELECT id FROM posts WHERE slug=? AND active=1',
                               (path.rsplit('/', 1)[1],)).fetchone()
            if pid:
                desc = _rowval(post_i18n_row(pid['id']), 'excerpt')
        elif path == '/blog':
            desc = ('放疗与肿瘤防治科普文章列表：治疗原理、治疗流程、副作用管理、'
                    '营养饮食与常见误区问答。' if L == 'zh' else
                    'Patient-education articles on radiotherapy and cancer care.')
        elif path.startswith('/cancer/'):
            r = db().execute('SELECT blurb_zh, blurb_en FROM cancer_types WHERE slug=?',
                             (path.rsplit('/', 1)[1],)).fetchone()
            if r:
                desc = _rowval(r, 'blurb_zh' if L == 'zh' else 'blurb_en')
        elif path.startswith('/category/'):
            cid = db().execute('SELECT id FROM categories WHERE slug=? AND active=1',
                               (path.rsplit('/', 1)[1],)).fetchone()
            if cid:
                desc = _rowval(cat_i18n_row(cid['id']), 'descr')
        elif path == '/categories':
            desc = ('按身体系统浏览 78 种常见肿瘤的中文科普介绍，' if L == 'zh' else
                    'Browse 78 cancer types organized by body system.')
            desc += '资料参考美国癌症协会（ACS）。' if L == 'zh' else ' Content referenced from ACS.'
        elif path == '/radiotherapy':
            desc = ('放疗科普专题：治疗流程、副作用管理、营养饮食与常见问答。' if L == 'zh' else
                    'Radiotherapy patient-education topics, side-effect care and FAQs.')
        elif path.startswith('/equipment'):
            desc = ('放疗设备与技术介绍：ZAP-X、直线加速器、质子重离子与 PET 影像。' if L == 'zh' else
                    'Radiotherapy equipment and technologies.')
        elif path == '/about':
            desc = ('关于本站：放疗物理师的肿瘤科普与患者教育网站。' if L == 'zh' else
                    'About this patient-education website on radiotherapy.')
    except Exception:
        desc = ''
    if desc and len(desc) > 158:
        desc = desc[:155] + '...'
    return {'meta_desc': desc or s('logo_sub') or ''}

@app.route('/')
def home():
    feat = post_cards(limit=4, featured_only=True)
    feat_ids = [f['post']['id'] for f in feat]
    ph = ','.join('?' * len(feat_ids)) if feat_ids else '-1'
    recent = post_cards(where=f'id NOT IN ({ph})', params=tuple(feat_ids), limit=8)
    cats = db().execute("SELECT * FROM categories WHERE active=1 AND slug NOT LIKE '\\_\\_cancer%' ESCAPE '\\' ORDER BY sort").fetchall()
    cat_rows = []
    for c in cats:
        i = cat_i18n_row(c['id'])
        cat_rows.append(dict(c=c, name=(i['name'] if i else c['slug']), descr=(i['descr'] if i else '')))
    return render_template('home.html', feat=feat, recent=recent, cats=cat_rows)

@app.route('/blog')
def all_posts():
    return render_template('list.html', title=t('all_posts'), cards=post_cards())

@app.route('/videos')
def all_videos():
    """全部视频列表页：自我介绍视频 + 普通短视频。"""
    return render_template('videos.html', title=t('all_videos'), videos=video_rows())

@app.route('/blog/<slug>')
def post_page(slug):
    r = db().execute('SELECT * FROM posts WHERE slug=? AND active=1', (slug,)).fetchone()
    if not r: abort(404)
    i18 = post_i18n_row(r['id'])
    c = db().execute('SELECT * FROM categories WHERE id=?', (r['category_id'],)).fetchone()
    ci = cat_i18n_row(r['category_id']) if c else None
    related = [x for x in post_cards(where='category_id=?', params=(r['category_id'],), limit=4) if x['post']['id'] != r['id']][:3]
    # V12.1：放疗科普文章详情页末尾显示免责声明（Codex 审查 #1）
    is_rt = bool(c and c['slug'] == 'radiotherapy')
    return render_template('post.html', post=r, title=i18['title'], excerpt=i18['excerpt'], body=i18['body'],
                           cat_name=(ci['name'] if ci else ''), cat_slug=(c['slug'] if c else ''), related=related,
                           rt_disclaimer=is_rt)

def _sys_img(slug):
    """系统插图优先级：jpg/webp 实拍图 → png（ACS 官方解剖图）→ svg 线稿。"""
    d = os.path.join(BASE, 'static', 'img', 'cancer-systems')
    for ext in ('.jpg', '.webp', '.png', '.svg'):
        if os.path.exists(os.path.join(d, f'{slug}{ext}')):
            return f'/static/img/cancer-systems/{slug}{ext}'
    return f'/static/img/cancer-systems/{slug}.svg'

@app.route('/categories')
def categories_page():
    """V3.1：按 cancer.org/cancer.html 逻辑组织——面包屑 + Hero + 查找区（搜索/最常见）
    + 按身体系统分区块的卡片网格 + 年轻人群区块。"""
    L = cur_lang()
    systems, yp_cards, common, total = [], [], [], 0
    for c in db().execute("SELECT * FROM categories WHERE active=1 AND slug NOT LIKE '\\_\\_cancer%' ESCAPE '\\' ORDER BY sort").fetchall():
        i = cat_i18n_row(c['id'])
        types = db().execute('SELECT * FROM cancer_types WHERE system_slug=? ORDER BY sort', (c['slug'],)).fetchall()
        total += len(types)
        if c['slug'] == 'younger-people' or c['slug'] == 'radiotherapy':
            YP_IMG = {'childhood-cancer': 'childhood', 'adolescents-young-adults': 'adolescents'}
            yp_cards = [dict(slug=t['slug'], name=ct_name(t, L),
                             en=t['name_en'] or '',
                             blurb=ct_blurb(t, L),
                             img=f'/static/img/cancer-systems/{YP_IMG.get(t["slug"], "younger-people")}.svg')
                        for t in types]
        else:
            systems.append(dict(slug=c['slug'], img=_sys_img(c['slug']),
                                name=(i['name'] if i else c['slug']), descr=(i['descr'] if i else ''),
                                count=len(types),
                                types=[dict(slug=t['slug'],
                                            name=ct_name(t, L),
                                            en=t['name_en'] or '',
                                            blurb=ct_blurb(t, L))
                                       for t in types]))
    # 最常见肿瘤（对齐 cancer.html「Most common cancers」快捷链接）
    COMMON = ['breast-cancer', 'colorectal-cancer', 'lung-cancer', 'prostate-cancer', 'skin-cancer']
    rows = db().execute(f"SELECT * FROM cancer_types WHERE slug IN ({','.join('?' * len(COMMON))})",
                        COMMON).fetchall()
    order = {s: i for i, s in enumerate(COMMON)}
    common = [dict(slug=t['slug'], name=ct_name(t, L))
              for t in sorted(rows, key=lambda r: order[r['slug']])]
    return render_template('categories.html', systems=systems, yp_cards=yp_cards,
                           total_types=total, common=common)

@app.route('/category/<slug>')
def category_page(slug):
    if slug == 'radiotherapy':
        return redirect('/radiotherapy')
    c = db().execute('SELECT * FROM categories WHERE slug=? AND active=1', (slug,)).fetchone()
    if not c: abort(404)
    ci = cat_i18n_row(c['id'])
    L = cur_lang()
    types = db().execute('SELECT * FROM cancer_types WHERE system_slug=? ORDER BY sort', (slug,)).fetchall()
    type_rows = [dict(t=t, name=ct_name(t, L),
                      blurb=ct_blurb(t, L)) for t in types]
    cards = post_cards(where='category_id=?', params=(c['id'],))
    return render_template('system_detail.html',
                           title=(ci['name'] if ci else slug), sub=(ci['descr'] if ci else ''),
                           types=type_rows, cards=cards, system_slug=slug)

def _rt_bold_escaped(s):
    """把纯文本里的 **加粗** 转义后转为 <strong>。"""
    parts = re.split(r'\*\*(.+?)\*\*', str(s or ''))
    return ''.join(f'<strong>{escape(p)}</strong>' if i % 2 else escape(p)
                   for i, p in enumerate(parts))


_RT_LINK_RE = re.compile(r'\[([^\]\n]{1,120})\]\((/[^\s)]{1,200})\)')
_RT_LINK_SAFE_RE = re.compile(r'/[A-Za-z0-9_\-/#]*')


@app.template_filter('rtbold')
def rt_bold(s):
    """正文段落安全渲染：转义后把 **加粗** 转为 <strong>，
    并把 [标题](/站内路径) 转为可点击站内链接（仅允许站内安全路径，V12.4）。"""
    text = str(s or '')
    out = []
    pos = 0
    for m in _RT_LINK_RE.finditer(text):
        out.append(_rt_bold_escaped(text[pos:m.start()]))
        label, href = m.group(1), m.group(2)
        if _RT_LINK_SAFE_RE.fullmatch(href):
            out.append('<a class="p-link" href="%s">%s</a>'
                       % (escape(href), _rt_bold_escaped(label)))
        else:
            out.append(escape(m.group(0)))
        pos = m.end()
    out.append(_rt_bold_escaped(text[pos:]))
    return Markup(''.join(out))

@app.route('/radiotherapy')
def radiotherapy_page():
    """V3.2：放疗科普专题页——Hero + 专题文章 + 常见问答。"""
    L = cur_lang()
    c = db().execute("SELECT id FROM categories WHERE slug='radiotherapy' AND active=1").fetchone()
    cards = post_cards(where='category_id=?', params=(c['id'],)) if c else []
    faq_list = RT_FAQS_I18N.get(L) or RT_FAQS
    faqs = [dict(q=q, a=a) for q, a in faq_list]
    return render_template('radiotherapy.html', cards=cards, faqs=faqs)

def _type_img(slug):
    """癌种专属插图优先级：webp（实拍图）→ jpg（实拍图）→ png（ACS 官方解剖图）
    → svg（定制线稿）。全无时回退系统插图。"""
    d = os.path.join(BASE, 'static', 'img', 'cancer-types')
    for ext in ('.webp', '.jpg', '.png', '.svg'):
        if os.path.exists(os.path.join(d, f'{slug}{ext}')):
            return f'/static/img/cancer-types/{slug}{ext}'
    return _sys_img(
        (db().execute('SELECT system_slug FROM cancer_types WHERE slug=?', (slug,)).fetchone() or {'system_slug': ''})['system_slug'])

@app.route('/cancer/<slug>')
def cancer_type_page(slug):
    t = db().execute('SELECT * FROM cancer_types WHERE slug=?', (slug,)).fetchone()
    if not t: abort(404)
    L = cur_lang()
    sysrow = db().execute('SELECT * FROM categories WHERE slug=?', (t['system_slug'],)).fetchone()
    sci = cat_i18n_row(sysrow['id']) if sysrow else None
    c = db().execute('SELECT * FROM cancer_types WHERE system_slug=? ORDER BY sort', (t['system_slug'],)).fetchall()
    idx = next((i for i, x in enumerate(c) if x['slug'] == slug), 0)
    prev_t = c[idx-1] if idx > 0 else None
    next_t = c[idx+1] if idx < len(c)-1 else None
    name = ct_name(t, L)
    en_name = t['name_en'] or ''
    zh_name = t['name_zh'] or ''
    blurb = ct_blurb(t, L)
    body = ct_body(t, L)
    body_paras = [p.strip() for p in body.split('\n\n') if p.strip()]
    # 相关文章：本癌种文章优先，其余用同系统其他癌种文章补足
    sys_cat = db().execute('SELECT id FROM categories WHERE slug=?', (t['system_slug'],)).fetchone()
    cards = post_cards(where='p.slug=?', params=(slug,), limit=1)
    have = {c['post']['slug'] for c in cards}
    if sys_cat:
        more = [c for c in post_cards(where='category_id=?', params=(sys_cat['id'],), limit=6)
                if c['post']['slug'] not in have]
    else:
        more = []
    cards += more[:max(0, 3 - len(cards))]
    prev_n = dict(prev_t) if prev_t else None
    next_n = dict(next_t) if next_t else None
    if prev_n: prev_n['name'] = ct_name(prev_t, L)
    if next_n: next_n['name'] = ct_name(next_t, L)
    return render_template('cancer_type.html', name=name, en_name=en_name, zh_name=zh_name,
                           blurb=blurb, body_paras=body_paras,
                           src_status=CANCER_CONTENT.get(slug, {}).get('status', 'ok'),
                           system_name=(sci['name'] if sci else t['system_slug']),
                           system_slug=t['system_slug'], prev=prev_n, next=next_n,
                           L=L, cards=cards, type_img=_type_img(slug))

def device_image_map():
    return {r['slug']: r['image'] for r in db().execute('SELECT slug,image FROM devices WHERE image IS NOT NULL AND image != ""').fetchall()}

@app.route('/privacy')
@app.route('/terms')
@app.route('/editorial-policy')
def legal_page():
    """法律与编辑政策页面（四语，人工撰写）。"""
    key = request.path.strip('/')
    L = cur_lang()
    data = LEGAL.get(key, {}).get(L) or LEGAL.get(key, {}).get(DEFAULT_LANG) or {}
    return render_template('legal.html', title=data.get('title', key),
                           sections=data.get('sections', []),
                           updated_label=data.get('updated_label', 'Updated'),
                           updated=LEGAL_UPDATED)

@app.route('/favicon.ico')
def favicon_ico():
    return app.send_static_file('img/favicon.ico')

@app.route('/robots.txt')
def robots():
    base = site_url()
    body = ("User-agent: *\nAllow: /\n"
            "Disallow: /admin\nDisallow: /setlang/\n"
            f"Sitemap: {base}/sitemap.xml\n")
    return app.response_class(body, mimetype='text/plain; charset=utf-8')

@app.route('/sitemap.xml')
def sitemap():
    base = site_url()
    urls = ['/', '/blog', '/categories', '/radiotherapy', '/about',
            '/privacy', '/terms', '/editorial-policy']
    for r in db().execute('SELECT slug FROM posts WHERE active=1'):
        urls.append('/blog/' + r['slug'])
    for r in db().execute('SELECT slug FROM cancer_types'):
        urls.append('/cancer/' + r['slug'])
    for r in db().execute("SELECT slug FROM categories WHERE active=1 AND slug NOT LIKE '\\_\\_cancer%' ESCAPE '\\'"):
        urls.append('/category/' + r['slug'])
    today = date.today().isoformat()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in dict.fromkeys(urls):
        lines.append(f'  <url><loc>{base}{u}</loc><lastmod>{today}</lastmod></url>')
    lines.append('</urlset>')
    return app.response_class('\n'.join(lines), mimetype='application/xml; charset=utf-8')

@app.route('/about')
def about():
    # V2.4/V2.6：设备相关页，设备区块数据来自 equipment_data.DEVICES，文案可在后台「界面文字」编辑，图片来自 devices.image
    return render_template('about.html', heading=s('about_heading'), body=s('about_body'),
                           devices=DEVICES, dev_imgs=device_image_map())

@app.route('/equipment/<slug>')
def equipment_detail(slug):
    d = next((x for x in DEVICES if x['slug'] == slug), None)
    if not d: abort(404)
    linked = []
    for r in db().execute('SELECT p.slug slug FROM device_posts dp JOIN posts p ON p.id=dp.post_id '
                          'JOIN devices dv ON dv.id=dp.device_id WHERE dv.slug=? ORDER BY p.date DESC', (slug,)):
        i18 = post_i18n_row_by_slug(r['slug'])
        linked.append(dict(slug=r['slug'], title=(i18['title'] if i18 else r['slug'])))
    img = device_image_map().get(slug)
    return render_template('equipment_detail.html', d=d, linked=linked, img=img)

@app.route('/equipment/<slug>/item/<int:n>')
def device_item_detail(slug, n):
    """V2.5 小项目详情页：新的网页布局，展示详细介绍 + 关联文章。"""
    d = next((x for x in DEVICES if x['slug'] == slug), None)
    if not d or not (1 <= n <= len(d['items'])): abort(404)
    L = cur_lang()
    zh_t, en_t, zh_b, en_b = d['items'][n-1]
    title = t(f'dev_{slug}_{n}_t')
    lead = t(f'dev_{slug}_{n}_b')
    row = db().execute('SELECT body FROM device_items WHERE device_slug=? AND item_no=? AND lang=?',
                       (slug, n, L)).fetchone()
    if not row:
        row = db().execute('SELECT body FROM device_items WHERE device_slug=? AND item_no=? AND lang=?',
                           (slug, n, DEFAULT_LANG)).fetchone()
    body = row['body'] if row else ''
    linked = []
    for r in db().execute('SELECT p.slug slug, p.image image, p.date date FROM device_item_posts ip '
                          'JOIN posts p ON p.id=ip.post_id WHERE ip.device_slug=? AND ip.item_no=? '
                          'ORDER BY ip.sort, p.date DESC', (slug, n)):
        i18 = post_i18n_row_by_slug(r['slug'])
        linked.append(dict(slug=r['slug'], title=(i18['title'] if i18 else r['slug']),
                           excerpt=(i18['excerpt'] if i18 else ''), image=r['image'], date=r['date']))
    # 兄弟小项目（同一设备的其他要点），便于横向跳转
    siblings = [dict(n=i, title=t(f'dev_{slug}_{i}_t')) for i in range(1, len(d['items'])+1)]
    return render_template('device_item_detail.html', d=d, n=n, title=title, lead=lead,
                           body=body, linked=linked, siblings=siblings, img=device_image_map().get(slug))

def post_i18n_row_by_slug(slug):
    return db().execute('SELECT title,excerpt,body FROM post_i18n WHERE post_id=(SELECT id FROM posts WHERE slug=?) AND lang=?',
                        (slug, cur_lang())).fetchone()

@app.route('/admin/devices')
def admin_devices():
    admin_required()
    rows = db().execute('SELECT * FROM devices ORDER BY sort').fetchall()
    out = []
    for e in rows:
        names = {r['lang']: r['name'] for r in db().execute('SELECT lang,name FROM device_i18n WHERE device_id=?', (e['id'],))}
        n = db().execute('SELECT COUNT(*) FROM device_posts WHERE device_id=?', (e['id'],)).fetchone()[0]
        out.append(dict(id=e['id'], slug=e['slug'], image=e['image'], sort=e['sort'], active=e['active'], names=names, posts=n))
    return render_template('admin/devices.html', rows=out)

@app.route('/admin/devices/<int:did>/edit', methods=['GET', 'POST'])
def admin_device_edit(did):
    admin_required()
    e = db().execute('SELECT * FROM devices WHERE id=?', (did,)).fetchone()
    if not e: abort(404)
    langs = [r['code'] for r in active_langs()]
    if request.method == 'POST':
        f = request.form
        upl = request.files.get('device_image')
        image = e['image']
        if upl and upl.filename:
            ext = os.path.splitext(upl.filename)[1].lower() or '.png'
            fname = f"device-{did}-{uuid.uuid4().hex[:6]}{ext}"
            upl.save(os.path.join(STATIC_IMG, fname))
            image = f'/static/img/{fname}'
        db().execute('UPDATE devices SET image=?, sort=? WHERE id=?',
                     (image, f.get('sort') or e['sort'], did))
        for L in langs:
            name = f.get(f'name__{L}', '')
            descr = f.get(f'descr__{L}', '')
            db().execute('INSERT INTO device_i18n(device_id,lang,name,descr) VALUES(?,?,?,?) '
                         'ON CONFLICT(device_id,lang) DO UPDATE SET name=excluded.name,descr=excluded.descr',
                         (did, L, name, descr))
        # 设备级关联文章
        db().execute('DELETE FROM device_posts WHERE device_id=?', (did,))
        for k in f:
            if k.startswith('post_') and k[5:].isdigit():
                db().execute('INSERT OR IGNORE INTO device_posts(device_id,post_id,sort) VALUES(?,?,?)',
                             (did, int(k[5:]), 0))
        # V2.5 每个小项目的详细内容 + 关联文章
        d = next((x for x in DEVICES if x['slug'] == e['slug']), None)
        nitems = len(d['items']) if d else 0
        for n in range(1, nitems+1):
            for L in langs:
                key = f'ibody__{n}__{L}'
                if key in f:
                    db().execute('INSERT INTO device_items(device_slug,item_no,lang,body) VALUES(?,?,?,?) '
                                 'ON CONFLICT(device_slug,item_no,lang) DO UPDATE SET body=excluded.body',
                                 (e['slug'], n, L, f[key]))
            db().execute('DELETE FROM device_item_posts WHERE device_slug=? AND item_no=?', (e['slug'], n))
            pfx = f'ipost__{n}__'
            for k in f:
                if k.startswith(pfx) and k[len(pfx):].isdigit():
                    db().execute('INSERT OR IGNORE INTO device_item_posts(device_slug,item_no,post_id,sort) VALUES(?,?,?,0)',
                                 (e['slug'], n, int(k[len(pfx):])))
        db().commit()
        return redirect(url_for('admin_devices'))
    i18n = {r['lang']: dict(r) for r in db().execute('SELECT * FROM device_i18n WHERE device_id=?', (did,))}
    linked = {r[0] for r in db().execute('SELECT post_id FROM device_posts WHERE device_id=?', (did,))}
    posts = []
    for p in db().execute('SELECT p.id, p.slug, pi.title FROM posts p LEFT JOIN post_i18n pi ON pi.post_id=p.id AND pi.lang=? ORDER BY p.date DESC,p.sort DESC', (cur_lang(),)):
        posts.append(dict(id=p['id'], title=p['title'] or p['slug'], linked=(p['id'] in linked)))
    # V2.5 小项目数据
    d = next((x for x in DEVICES if x['slug'] == e['slug']), None)
    items = []
    if d:
        for n, (zh_t, en_t, zh_b, en_b) in enumerate(d['items'], 1):
            bodies = {r['lang']: r['body'] for r in db().execute(
                'SELECT lang,body FROM device_items WHERE device_slug=? AND item_no=?', (e['slug'], n))}
            ilinked = {r[0] for r in db().execute(
                'SELECT post_id FROM device_item_posts WHERE device_slug=? AND item_no=?', (e['slug'], n))}
            items.append(dict(n=n, zh_t=zh_t, en_t=en_t, bodies=bodies,
                              posts=[dict(id=p['id'], title=p['title'], linked=(p['id'] in ilinked)) for p in posts]))
    return render_template('admin/device_edit.html', e=e, langs=langs, i18n=i18n, posts=posts, items=items)

@app.route('/search')
def search():
    q = (request.args.get('q') or '').strip()
    cards = []
    if q:
        L = cur_lang()
        rows = db().execute("""SELECT DISTINCT p.* FROM posts p JOIN post_i18n i ON i.post_id=p.id
                               WHERE p.active=1 AND (i.title LIKE ? OR i.excerpt LIKE ?) ORDER BY p.date DESC LIMIT 30""",
                            (f'%{q}%', f'%{q}%')).fetchall()
        for r in rows:
            i18 = post_i18n_row(r['id'])
            c = db().execute('SELECT * FROM categories WHERE id=?', (r['category_id'],)).fetchone()
            ci = cat_i18n_row(r['category_id']) if c else None
            cards.append(dict(post=r, title=i18['title'], excerpt=i18['excerpt'],
                              cat_name=(ci['name'] if ci else ''), cat_slug=(c['slug'] if c else ''), cat_id=r['category_id']))
    return render_template('list.html', title=t('search_results'), sub=f"{t('search_for')} “{q}”", cards=cards)

@app.route('/subscribe', methods=['POST'])
def subscribe():
    email = (request.form.get('email') or '').strip()
    if re.match(r'^[^@\s]+@[^@\s]+\.[^@\s]+$', email):
        db().execute('INSERT INTO subscribers(email, ts) VALUES(?,?)',
                     (email, datetime.datetime.now().isoformat(timespec='seconds')))
        db().commit()
        session['flash'] = t('sub_ok')
    else:
        session['flash'] = t('sub_bad')
    return redirect(url_for('home') + '#newsletter')

@app.route('/setlang/<code>')
def setlang(code):
    resp = redirect(request.referrer or url_for('home'))
    resp.set_cookie('lang', code, max_age=31536000)
    return resp

# ---------------------------------------------------------------- admin
def admin_required():
    if not session.get('admin'):
        abort(redirect(url_for('admin_login')))

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        pw = request.form.get('password') or ''
        row = db().execute("SELECT value FROM settings WHERE key='admin_pass'").fetchone()
        if row and check_password_hash(row['value'], pw):
            session['admin'] = True
            return redirect(url_for('admin_dash'))
        flash('密码不对')
    return render_template('admin/login.html')

@app.route('/admin')
def admin_dash():
    admin_required()
    n = lambda q: db().execute(q).fetchone()[0]
    stats = dict(posts=n('SELECT COUNT(*) FROM posts'), cats=n('SELECT COUNT(*) FROM categories'),
                 subs=n('SELECT COUNT(*) FROM subscribers'), langs=n('SELECT COUNT(*) FROM languages WHERE active=1'))
    return render_template('admin/dashboard.html', stats=stats)

@app.route('/admin/posts')
def admin_posts():
    admin_required()
    rows = db().execute('SELECT p.*, c.slug cat FROM posts p LEFT JOIN categories c ON c.id=p.category_id ORDER BY p.date DESC').fetchall()
    out = []
    for r in rows:
        i18 = db().execute('SELECT title FROM post_i18n WHERE post_id=? AND lang=?', (r['id'], DEFAULT_LANG)).fetchone()
        out.append((r, i18['title'] if i18 else r['slug']))
    return render_template('admin/posts.html', rows=out)

@app.route('/admin/export')
def admin_export():
    """V12.2：一键导出 GitHub 友好数据包——site-data/*.json（文章/分类/癌种/设置）
    + cloudflare-media/ 清单（媒体文件相对路径清单，供 wrangler 上传 R2/Pages）。"""
    admin_required()
    out = os.path.join(BASE, 'site-data')
    os.makedirs(out, exist_ok=True)
    def dump(name, rows):
        with open(os.path.join(out, name), 'w', encoding='utf-8') as fh:
            json.dump(rows, fh, ensure_ascii=False, indent=1, default=str)
    posts = [dict(r) for r in db().execute('SELECT * FROM posts WHERE active=1 ORDER BY sort, date').fetchall()]
    i18n = [dict(r) for r in db().execute('SELECT * FROM post_i18n').fetchall()]
    cats = [dict(r) for r in db().execute('SELECT * FROM categories WHERE active=1').fetchall()]
    cat_i18n = [dict(r) for r in db().execute('SELECT * FROM category_i18n').fetchall()]
    ctypes = [dict(r) for r in db().execute('SELECT * FROM cancer_types').fetchall()]
    vids = [dict(r) for r in db().execute('SELECT * FROM videos ORDER BY sort, id').fetchall()]
    vid_i18n = [dict(r) for r in db().execute('SELECT * FROM video_i18n').fetchall()]
    st = {}
    for r in db().execute('SELECT * FROM settings').fetchall():
        st.setdefault(r['key'], {})[r['lang']] = r['value']
    dump('posts.json', posts)
    dump('post_i18n.json', i18n)
    dump('categories.json', cats)
    dump('category_i18n.json', cat_i18n)
    dump('cancer_types.json', ctypes)
    dump('videos.json', vids)
    dump('video_i18n.json', vid_i18n)
    dump('settings.json', st)
    # 媒体清单（供 Cloudflare R2/Pages 上传：图片 + 视频，均相对 static/）
    media = []
    for root in ('img', 'uploads', 'subtitles'):
        d = os.path.join(BASE, 'static', root)
        for dp, _, fns in os.walk(d):
            for fn in fns:
                if os.path.splitext(fn)[1].lower() in ('.webp', '.jpg', '.jpeg', '.png', '.gif', '.svg',
                                                       '.mp4', '.webm', '.mov', '.m4v', '.ogv', '.vtt'):
                    media.append(f'/static/{os.path.relpath(os.path.join(dp, fn), os.path.join(BASE, "static")).replace(os.sep, "/")}')
    dump('media-manifest.json', sorted(media))
    flash(f'导出完成：site-data/ 共 7 个文件，媒体清单 {len(media)} 项')
    return redirect(url_for('admin_dash'))

@app.route('/admin/posts/new', methods=['GET', 'POST'])
@app.route('/admin/posts/<int:pid>/edit', methods=['GET', 'POST'])
def admin_post_edit(pid=None):
    admin_required()
    post = db().execute('SELECT * FROM posts WHERE id=?', (pid,)).fetchone() if pid else None
    langs = [r['code'] for r in active_langs()]
    cats = db().execute("SELECT * FROM categories WHERE slug NOT LIKE '\\_\\_cancer%' ESCAPE '\\' ORDER BY sort").fetchall()
    if request.method == 'POST':
        f = request.form
        slug = (f.get('slug') or '').strip() or uuid.uuid4().hex[:10]
        img = f.get('image') or ''
        upl = request.files.get('img_file')
        if upl and upl.filename:
            ext = os.path.splitext(upl.filename)[1].lower() or '.png'
            fname = f"{slug}-{uuid.uuid4().hex[:6]}{ext}"
            upl.save(os.path.join(STATIC_IMG, fname))
            img = f'/static/img/{fname}'
        # 视频上传（V12.2）：优先文件上传，其次外部 URL
        video = f.get('vid_url') or ''
        vupl = request.files.get('vid_file')
        if vupl and vupl.filename:
            ext = os.path.splitext(vupl.filename)[1].lower()
            if ext in ALLOWED_VIDEO_EXT:
                fname = f"{slug}-{uuid.uuid4().hex[:6]}{ext}"
                vupl.save(os.path.join(UPLOAD_VIDEO, fname))
                video = f'/static/uploads/videos/{fname}'
        fields = dict(slug=slug, date=f.get('date') or '2026-01-01', category_id=int(f.get('category_id') or 1),
                      image=img, featured=1 if f.get('featured') else 0, author=f.get('author') or 'Jorn Zik',
                      read_min=int(f.get('read_min') or 1), sort=int(f.get('sort') or 0),
                      active=1 if f.get('active') else 0)
        if post:
            db().execute('UPDATE posts SET slug=?,date=?,category_id=?,image=?,featured=?,author=?,read_min=?,sort=?,active=?,video=? WHERE id=?',
                         (*fields.values(), video, pid))
        else:
            db().execute('INSERT INTO posts(slug,date,category_id,image,featured,author,read_min,sort,active,video) VALUES(?,?,?,?,?,?,?,?,?,?)',
                         (*tuple(fields.values()), video))
            pid = db().execute('SELECT last_insert_rowid()').fetchone()[0]
        for L in langs:
            ti = f.get(f'title_{L}', ''); ex = f.get(f'excerpt_{L}', ''); bo = f.get(f'body_{L}', '')
            db().execute('INSERT INTO post_i18n(post_id,lang,title,excerpt,body) VALUES(?,?,?,?,?) '
                         'ON CONFLICT(post_id,lang) DO UPDATE SET title=excluded.title, excerpt=excluded.excerpt, body=excluded.body',
                         (pid, L, ti, ex, bo))
        db().commit()
        return redirect(url_for('admin_posts'))
    i18ns = {r['lang']: r for r in db().execute('SELECT * FROM post_i18n WHERE post_id=?', (pid,)).fetchall()} if pid else {}
    return render_template('admin/post_edit.html', post=post, cats=cats, langs=langs, i18ns=i18ns)

@app.route('/admin/posts/<int:pid>/delete', methods=['POST'])
def admin_post_del(pid):
    admin_required()
    db().execute('DELETE FROM post_i18n WHERE post_id=?', (pid,))
    db().execute('DELETE FROM posts WHERE id=?', (pid,))
    db().commit()
    return redirect(url_for('admin_posts'))

@app.route('/admin/categories')
def admin_cats():
    admin_required()
    cats = db().execute("SELECT * FROM categories WHERE slug NOT LIKE '\\_\\_cancer%' ESCAPE '\\' ORDER BY sort").fetchall()
    return render_template('admin/categories.html', cats=cats, i18n=lambda cid: cat_i18n_row(cid))

@app.route('/admin/categories/new', methods=['GET', 'POST'])
@app.route('/admin/categories/<int:cid>/edit', methods=['GET', 'POST'])
def admin_cat_edit(cid=None):
    admin_required()
    cat = db().execute('SELECT * FROM categories WHERE id=?', (cid,)).fetchone() if cid else None
    langs = [r['code'] for r in active_langs()]
    if request.method == 'POST':
        f = request.form
        slug = (f.get('slug') or '').strip() or uuid.uuid4().hex[:8]
        if cat:
            db().execute('UPDATE categories SET slug=?,sort=?,active=? WHERE id=?',
                         (slug, int(f.get('sort') or 0), 1 if f.get('active') else 0, cid))
        else:
            db().execute('INSERT INTO categories(slug,sort,active) VALUES(?,?,?)',
                         (slug, int(f.get('sort') or 0), 1 if f.get('active') else 0))
            cid = db().execute('SELECT last_insert_rowid()').fetchone()[0]
        for L in langs:
            db().execute('INSERT INTO category_i18n(cat_id,lang,name,descr) VALUES(?,?,?,?) '
                         'ON CONFLICT(cat_id,lang) DO UPDATE SET name=excluded.name, descr=excluded.descr',
                         (cid, L, f.get(f'name_{L}', ''), f.get(f'descr_{L}', '')))
        db().commit()
        return redirect(url_for('admin_cats'))
    i18ns = {r['lang']: r for r in db().execute('SELECT * FROM category_i18n WHERE cat_id=?', (cid,)).fetchall()} if cid else {}
    return render_template('admin/category_edit.html', cat=cat, langs=langs, i18ns=i18ns)


# ---------------------------------------------------------------- admin videos
@app.route('/admin/videos')
def admin_videos():
    admin_required()
    rows = db().execute('SELECT * FROM videos ORDER BY sort, id').fetchall()
    L = DEFAULT_LANG
    out = []
    for r in rows:
        i = db().execute('SELECT title FROM video_i18n WHERE video_id=? AND lang=?', (r['id'], L)).fetchone()
        out.append(dict(id=r['id'], file=r['file'], duration=r['duration'], sort=r['sort'],
                        active=r['active'], title=(i['title'] if i else r['file'].split('/')[-1])))
    return render_template('admin/videos.html', videos=out)


@app.route('/admin/videos/new', methods=['GET', 'POST'])
@app.route('/admin/videos/<int:vid>/edit', methods=['GET', 'POST'])
def admin_video_edit(vid=None):
    admin_required()
    v = db().execute('SELECT * FROM videos WHERE id=?', (vid,)).fetchone() if vid else None
    langs = [r['code'] for r in active_langs()]
    if request.method == 'POST':
        f = request.form
        vfile = (f.get('file') or '').strip()
        up = request.files.get('video_file')
        if up and up.filename:
            ext = os.path.splitext(up.filename)[1].lower()
            if ext in ALLOWED_VIDEO_EXT:
                fname = f"clip-{uuid.uuid4().hex[:6]}{ext}"
                up.save(os.path.join(UPLOAD_VIDEO, fname))
                vfile = f'/static/uploads/videos/{fname}'
        if not vfile:
            flash('请填写视频地址或上传视频')
            return redirect(request.path)
        if v:
            db().execute('UPDATE videos SET file=?,duration=?,sort=?,active=? WHERE id=?',
                         (vfile, (f.get('duration') or '').strip(), int(f.get('sort') or 0), 1 if f.get('active') else 0, vid))
        else:
            db().execute('INSERT INTO videos(file,duration,sort,active) VALUES(?,?,?,?)',
                         (vfile, (f.get('duration') or '').strip(), int(f.get('sort') or 0), 1 if f.get('active') else 0))
            vid = db().execute('SELECT last_insert_rowid()').fetchone()[0]
        for L in langs:
            db().execute('INSERT INTO video_i18n(video_id,lang,title,descr) VALUES(?,?,?,?) '
                         'ON CONFLICT(video_id,lang) DO UPDATE SET title=excluded.title, descr=excluded.descr',
                         (vid, L, f.get(f'title_{L}', ''), f.get(f'descr_{L}', '')))
        db().commit()
        flash('视频已保存')
        return redirect(url_for('admin_videos'))
    i18ns = {r['lang']: r for r in db().execute('SELECT * FROM video_i18n WHERE video_id=?', (vid,)).fetchall()} if vid else {}
    return render_template('admin/video_edit.html', video=v, langs=langs, i18ns=i18ns)


@app.route('/admin/videos/<int:vid>/delete', methods=['POST'])
def admin_video_delete(vid):
    admin_required()
    db().execute('DELETE FROM video_i18n WHERE video_id=?', (vid,))
    db().execute('DELETE FROM videos WHERE id=?', (vid,))
    db().commit()
    flash('视频已删除')
    return redirect(url_for('admin_videos'))


SETTINGS_KEYS = ['logo_text', 'logo_sub', 'bio_heading', 'bio_text', 'avatar', 'nl_heading', 'nl_hint',
                 'footer_text', 'about_heading', 'about_body',
                 'author_name', 'author_title', 'author_org', 'author_cred',
                 'contact_email', 'contact_phone', 'contact_fb', 'contact_tiktok', 'contact_wechat',
                 'contact_wechat_qr', 'media_base_url', 'site_url',
                 'home_video', 'home_video_title', 'home_video_desc', 'home_video_cdn']

@app.route('/admin/settings', methods=['GET', 'POST'])
def admin_settings():
    admin_required()
    langs = [r['code'] for r in active_langs()]
    if request.method == 'POST':
        f = request.form
        upl = request.files.get('avatar_file')
        if upl and upl.filename:
            ext = os.path.splitext(upl.filename)[1].lower() or '.png'
            fname = f"avatar-{uuid.uuid4().hex[:6]}{ext}"
            upl.save(os.path.join(STATIC_IMG, fname))
            for L in langs:
                db().execute('INSERT INTO settings(key,lang,value) VALUES(?,?,?) ON CONFLICT(key,lang) DO UPDATE SET value=excluded.value',
                             ('avatar', L, f'/static/img/{fname}'))
        # 微信二维码上传（V12.2）
        qrupl = request.files.get('wechat_qr_file')
        if qrupl and qrupl.filename:
            ext = os.path.splitext(qrupl.filename)[1].lower() or '.png'
            fname = f"wechat-qr-{uuid.uuid4().hex[:6]}{ext}"
            qrupl.save(os.path.join(STATIC_IMG, fname))
            for L in langs:
                db().execute('INSERT INTO settings(key,lang,value) VALUES(?,?,?) ON CONFLICT(key,lang) DO UPDATE SET value=excluded.value',
                             ('contact_wechat_qr', L, f'/static/img/{fname}'))
        # 首页视频展示位（V12.2.23）：地址全语言共用，优先文件上传，其次表单地址
        if f'home_video__{langs[0]}' in f:
            hv = (f.get(f'home_video__{langs[0]}') or '').strip()
            hvupl = request.files.get('home_video_file')
            if hvupl and hvupl.filename:
                ext = os.path.splitext(hvupl.filename)[1].lower()
                if ext in ALLOWED_VIDEO_EXT:
                    fname = f"home-intro-{uuid.uuid4().hex[:6]}{ext}"
                    hvupl.save(os.path.join(UPLOAD_VIDEO, fname))
                    hv = f'/static/uploads/videos/{fname}'
            if hv:
                for L in langs:
                    db().execute('INSERT INTO settings(key,lang,value) VALUES(?,?,?) ON CONFLICT(key,lang) DO UPDATE SET value=excluded.value',
                                 ('home_video', L, hv))
            else:
                for L in langs:
                    db().execute("DELETE FROM settings WHERE key='home_video' AND lang=?", (L,))
        for k in SETTINGS_KEYS:
            if k in ('avatar', 'home_video'): continue
            for L in langs:
                v = f.get(f'{k}__{L}')
                if v is None: continue
                db().execute('INSERT INTO settings(key,lang,value) VALUES(?,?,?) ON CONFLICT(key,lang) DO UPDATE SET value=excluded.value',
                             (k, L, v))
        # 文案样式 font/color/size（color 勾选"默认"则存空）
        for k in TEXT_KEYS:
            for L in langs:
                # 仅当该字段样式控件出现在表单里才保存（避免部分提交清空其他字段）
                if f'sty__{k}__{L}__font' not in f and f'sty__{k}__{L}__size' not in f:
                    continue
                font = f.get(f'sty__{k}__{L}__font', '') or ''
                color = '' if f.get(f'sty__{k}__{L}__color_def') else (f.get(f'sty__{k}__{L}__color', '') or '')
                size = f.get(f'sty__{k}__{L}__size', '') or ''
                db().execute('INSERT INTO text_styles(key,lang,font,color,size) VALUES(?,?,?,?,?) '
                             'ON CONFLICT(key,lang) DO UPDATE SET font=excluded.font,color=excluded.color,size=excluded.size',
                             (k, L, font, color, size))
        pw = f.get('new_pass')
        if pw:
            db().execute('INSERT INTO settings(key,lang,value) VALUES("admin_pass","-",?) ON CONFLICT(key,lang) DO UPDATE SET value=excluded.value',
                         (generate_password_hash(pw),))
        db().commit()
        return redirect(url_for('admin_settings'))
    vals = {}
    for k in SETTINGS_KEYS:
        vals[k] = {L: (db().execute('SELECT value FROM settings WHERE key=? AND lang=?', (k, L)).fetchone() or {'value': ''})['value'] for L in langs}
    styles = {}
    for k in TEXT_KEYS:
        styles[k] = {}
        for L in langs:
            r = db().execute('SELECT font,color,size FROM text_styles WHERE key=? AND lang=?', (k, L)).fetchone()
            styles[k][L] = dict(r) if r else {'font': '', 'color': '', 'size': ''}
    return render_template('admin/settings.html', keys=SETTINGS_KEYS, vals=vals, langs=langs,
                           styles=styles, TEXT_KEYS=TEXT_KEYS, FONT_OPTIONS=FONT_OPTIONS,
                           FIELD_LABELS=FIELD_LABELS)

@app.route('/admin/ui', methods=['GET', 'POST'])
def admin_ui():
    admin_required()
    langs = [r['code'] for r in active_langs()]
    if request.method == 'POST':
        f = request.form
        for k in f:
            if '__' not in k: continue
            key, L = k.rsplit('__', 1)
            db().execute('INSERT INTO ui(key,lang,text) VALUES(?,?,?) ON CONFLICT(key,lang) DO UPDATE SET text=excluded.text',
                         (key, L, f[k]))
        db().commit()
        return redirect(url_for('admin_ui'))
    keys = [r['key'] for r in db().execute('SELECT DISTINCT key FROM ui ORDER BY key').fetchall()]
    vals = {k: {L: (db().execute('SELECT text FROM ui WHERE key=? AND lang=?', (k, L)).fetchone() or {'text': ''})['text'] for L in langs} for k in keys}
    return render_template('admin/ui.html', keys=keys, vals=vals, langs=langs)

@app.route('/admin/languages', methods=['GET', 'POST'])
def admin_langs():
    admin_required()
    if request.method == 'POST':
        act = request.form.get('action')
        if act == 'add':
            code = (request.form.get('code') or '').strip().lower()
            name = (request.form.get('name') or '').strip()
            if code and name:
                db().execute('INSERT OR IGNORE INTO languages VALUES(?,?,0,(SELECT IFNULL(MAX(sort),0)+1 FROM languages))', (code, name))
        elif act == 'toggle':
            db().execute('UPDATE languages SET active=1-active WHERE code=?', (request.form.get('code'),))
        db().commit()
        return redirect(url_for('admin_langs'))
    rows = db().execute('SELECT * FROM languages ORDER BY sort').fetchall()
    return render_template('admin/languages.html', rows=rows)

@app.route('/admin/subscribers')
def admin_subs():
    admin_required()
    rows = db().execute('SELECT * FROM subscribers ORDER BY id DESC').fetchall()
    return render_template('admin/subscribers.html', rows=rows)

# flash bridge for front pages
@app.context_processor
def inject_flash():
    f = session.pop('flash', None)
    return dict(front_flash=f)

seed()

def migrate_v24():
    """V2.4 设备相关：写入设备文案词条并改名导航。幂等，可重复执行。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    # V2.5 新表：小项目详细内容 + 小项目关联文章
    con.executescript('''
      CREATE TABLE IF NOT EXISTS device_items(device_slug TEXT NOT NULL, item_no INTEGER NOT NULL, lang TEXT NOT NULL, body TEXT, PRIMARY KEY(device_slug,item_no,lang));
      CREATE TABLE IF NOT EXISTS device_item_posts(device_slug TEXT NOT NULL, item_no INTEGER NOT NULL, post_id INTEGER NOT NULL, sort INTEGER DEFAULT 0, PRIMARY KEY(device_slug,item_no,post_id));
    ''')
    # 设备文案词条（dev_*）与开发用键：全量刷新，保证与 equipment_data.py 一致
    for k, en, zh in ui_entries():
        if k.startswith('dev_') and k not in ('dev_more', 'dev_points', 'dev_related'):
            cur.execute('INSERT INTO ui(key,lang,text) VALUES(?,?,?) ON CONFLICT(key,lang) DO UPDATE SET text=excluded.text', (k, 'en', en))
            cur.execute('INSERT INTO ui(key,lang,text) VALUES(?,?,?) ON CONFLICT(key,lang) DO UPDATE SET text=excluded.text', (k, 'zh', zh))
        else:
            cur.execute('INSERT OR IGNORE INTO ui(key,lang,text) VALUES(?,?,?)', (k, 'en', en))
            cur.execute('INSERT OR IGNORE INTO ui(key,lang,text) VALUES(?,?,?)', (k, 'zh', zh))
    # 导航改名需要强制生效（旧库里已有 about/categories）
    for k, (en, zh) in NAV_RENAME.items():
        cur.execute('UPDATE ui SET text=? WHERE key=? AND lang=?', (zh, k, 'zh'))
        cur.execute('UPDATE ui SET text=? WHERE key=? AND lang=?', (en, k, 'en'))
    # 左栏引导文案：仅当仍是旧版源站默认值时才更新（不覆盖用户自定义）
    for k, (en, zh) in INTRO.items():
        cur.execute('UPDATE ui SET text=? WHERE key=? AND lang=? AND text=?',
                    (zh, k, 'zh', '阅读。学习。做出更好的网站。'))
        cur.execute('UPDATE ui SET text=? WHERE key=? AND lang=? AND text=?',
                    (en, k, 'en', 'Read. Learn. Build better websites.'))
    # 同步设备表：设为 10 个设备（保留已有，新增缺失），按用户指定顺序
    order = {d['slug']: d['sort'] for d in DEVICES}
    for d in DEVICES:
        cur.execute('INSERT OR IGNORE INTO devices(slug,sort,active) VALUES(?,?,1)', (d['slug'], d['sort']))
        cur.execute('UPDATE devices SET sort=?,active=1 WHERE slug=?', (d['sort'], d['slug']))
        row = cur.execute('SELECT id FROM devices WHERE slug=?', (d['slug'],)).fetchone()
        did = row[0]
        cur.execute('INSERT OR IGNORE INTO device_i18n(device_id,lang,name,descr) VALUES(?,?,?,?)',
                    (did, 'zh', d['h_zh'], d['d_zh']))
        cur.execute('INSERT OR IGNORE INTO device_i18n(device_id,lang,name,descr) VALUES(?,?,?,?)',
                    (did, 'en', d['h_en'], d['d_en']))
        # 默认设备图片：仅当该设备尚未设置图片时填充（不覆盖后台上传）
        img = DEFAULT_IMAGES.get(d['slug'])
        if img:
            cur.execute('UPDATE devices SET image=? WHERE slug=? AND (image IS NULL OR image="")', (img, d['slug']))
    # 小项目正文种子：仅当该小项目该语言尚无正文时填充（不覆盖后台编辑）
    for slug, items in ITEM_CONTENT.items():
        for no, (zh, en) in items.items():
            for lang, body in (('zh', zh), ('en', en)):
                cur.execute('INSERT OR IGNORE INTO device_items(device_slug,item_no,lang,body) VALUES(?,?,?,?)',
                            (slug, no, lang, body))
    con.commit(); con.close()

def migrate_video_column():
    """V12.2：posts 表增加 video 字段（文章视频，存 /static/uploads/videos/ 路径
    或外部 URL）。幂等：已存在则跳过。"""
    con = sqlite3.connect(DB)
    cols = [r[1] for r in con.execute('PRAGMA table_info(posts)').fetchall()]
    if 'video' not in cols:
        con.execute('ALTER TABLE posts ADD COLUMN video TEXT')
        con.commit()
    con.close()


def migrate_cancer():
    """V2.92 肿瘤分类 ACS 重建：删除原分类数据全量重建（13 身体系统 + 年轻人群区块，
    含 ACS 官方原文描述），重建 79→78 种具体癌症类型，重映射文章分类，
    清理已不存在的癌症文章。幂等：settings 标记 cancer_v2_acs。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    con.executescript('''
      CREATE TABLE IF NOT EXISTS cancer_types(slug TEXT PRIMARY KEY, system_slug TEXT NOT NULL, sort INTEGER DEFAULT 0,
        name_zh TEXT, name_en TEXT, blurb_zh TEXT, blurb_en TEXT, body_zh TEXT DEFAULT '', body_en TEXT DEFAULT '');
    ''')
    # 兼容已有库：缺列则补列
    exist_cols = [r[1] for r in cur.execute('PRAGMA table_info(cancer_types)').fetchall()]
    if 'body_zh' not in exist_cols: cur.execute("ALTER TABLE cancer_types ADD COLUMN body_zh TEXT DEFAULT ''")
    if 'body_en' not in exist_cols: cur.execute("ALTER TABLE cancer_types ADD COLUMN body_en TEXT DEFAULT ''")
    cur.execute("SELECT value FROM settings WHERE key='cancer_v2_acs'")
    migrated = cur.fetchone() is not None
    if not migrated:
        # 1) 删除原来数据：全部旧分类（含旧标记行）及其翻译
        cur.execute('UPDATE posts SET category_id=NULL')
        cur.execute('DELETE FROM category_i18n')
        cur.execute('DELETE FROM categories')
        # 2) 重建：13 个身体系统 + 年轻人群区块，顺序与 ACS 原站一致
        for i, s in enumerate(CANCER_SYSTEMS):
            cur.execute('INSERT INTO categories(slug,sort,active) VALUES(?,?,1)', (s['slug'], i))
            cid = cur.lastrowid
            cur.execute('INSERT INTO category_i18n VALUES(?,?,?,?)', (cid, 'en', s['name_en'], s['descr_en']))
            cur.execute('INSERT INTO category_i18n VALUES(?,?,?,?)', (cid, 'zh', s['name_zh'], s['descr_zh']))
    # 3) 癌症类型全量刷新（与数据源保持一致，含正文）
    # V12.2.22.9 修复：原逻辑每次启动 DELETE+重建，INSERT 只写中英文字段，
    # 导致重启后已翻译的俄/越字段（name/blurb/body_ru/vi）被清空。
    # 这里在删除前先备份这些字段，写回时一并恢复，保证迁移幂等不丢翻译。
    i18n_cols = [c for c in ('name_ru','blurb_ru','body_ru','name_vi','blurb_vi','body_vi')
                 if c in exist_cols]
    saved_i18n = {}
    if i18n_cols:
        for row in cur.execute('SELECT slug,' + ','.join(i18n_cols) + ' FROM cancer_types').fetchall():
            saved_i18n[row[0]] = row[1:]
    cur.execute('DELETE FROM cancer_types')
    for s in CANCER_SYSTEMS:
        for i, (slug, zh, en, bzh, ben) in enumerate(s['children']):
            cc = CANCER_CONTENT.get(slug, {})
            vals = saved_i18n.get(slug, [''] * len(i18n_cols))
            cols = 'slug,system_slug,sort,name_zh,name_en,blurb_zh,blurb_en,body_zh,body_en' + ''.join(',' + c for c in i18n_cols)
            ph = ','.join('?' * (9 + len(i18n_cols)))
            # V12.2.22.9：数据源里的 BCR::ABL1 会被 i18n-validate 当作占位符误报，统一写法
            ben_src = (cc.get('en_source', '') or '').replace('BCR:: ABL1', 'BCR-ABL1') \
                                                     .replace('BCR::ABL1', 'BCR-ABL1') \
                                                     .replace('BCR: ABL1', 'BCR-ABL1')
            cur.execute(f'INSERT INTO cancer_types({cols}) VALUES({ph})',
                        (slug, s['slug'], i, zh, en, bzh, ben,
                         cc.get('zh_body', '') or '', ben_src) + tuple(vals))
    cat_ids = dict(cur.execute('SELECT slug,id FROM categories').fetchall())
    if not migrated:
        # 4) 重映射文章分类：按文章 slug 查所属系统
        posts = cur.execute('SELECT id,slug FROM posts').fetchall()
        sysmap = dict(cur.execute('SELECT slug,system_slug FROM cancer_types').fetchall())
        for pid, pslug in posts:
            cur.execute('UPDATE posts SET category_id=? WHERE id=?', (cat_ids.get(sysmap.get(pslug, '')), pid))
        # 5) 清理已不存在的癌症文章（如数据源删减的 young-adults）
        stale = [r[0] for r in cur.execute('SELECT id FROM posts WHERE slug NOT IN (SELECT slug FROM cancer_types)').fetchall()]
        if stale:
            ph = ','.join('?' * len(stale))
            cur.execute(f'DELETE FROM post_i18n WHERE post_id IN ({ph})', stale)
            cur.execute(f'DELETE FROM posts WHERE id IN ({ph})', stale)
        # 6) 数据源新增的癌症补文章
        have = {r[0] for r in cur.execute('SELECT slug FROM posts').fetchall()}
        missing = [r for r in cur.execute('SELECT slug,system_slug,name_zh,name_en,blurb_zh,blurb_en,body_zh,body_en FROM cancer_types ORDER BY system_slug,sort').fetchall() if r[0] not in have]
        d0 = date(2026, 6, 30)
        base = cur.execute('SELECT COUNT(*) FROM posts').fetchone()[0]
        for j, r in enumerate(missing):
            cslug, system, zh_name, en_name, bzh, ben, body_zh, body_en = r
            dt = (d0 - _td(days=2 * (base + j))).isoformat()
            read_min = max(2, len(body_zh or '') // 380 + 2)
            cur.execute('INSERT INTO posts(slug,date,category_id,image,featured,author,read_min,sort,active) VALUES(?,?,?,?,?,?,?,?,1)',
                        (cslug, dt, cat_ids.get(system), _sys_img(system),
                         1 if cslug in CANCER_FEATURED else 0, '', read_min, base + j))
            pid = cur.lastrowid
            cur.execute('INSERT INTO post_i18n(post_id,lang,title,excerpt,body) VALUES(?,?,?,?,?)',
                        (pid, 'zh', f'{zh_name}——概述与关键事实', bzh or '', body_zh or ''))
            cur.execute('INSERT INTO post_i18n(post_id,lang,title,excerpt,body) VALUES(?,?,?,?,?)',
                        (pid, 'en', f'{en_name}: Overview and Key Facts', ben or '', body_en or ''))
        cur.execute("INSERT INTO settings(key,lang,value) VALUES('cancer_v2_acs','en','done')")
    con.commit(); con.close()

# 常见癌症设为首页精选
CANCER_FEATURED = {'lung-cancer', 'breast-cancer', 'liver-cancer', 'stomach-cancer'}

def migrate_posts_cancer():
    """V2.9.2：把 12 篇 Framer 示例文章替换为 79 篇癌症科普文章
    （正文译自 cancer.org，部分补充自 cancer.gov）。幂等：通过 settings 标记只执行一次。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT value FROM settings WHERE key='posts_cancer_v1'")
    if cur.fetchone():
        con.close(); return
    cur.execute('SELECT id FROM posts')
    old_ids = [r[0] for r in cur.fetchall()]
    if old_ids:
        ph = ','.join('?' * len(old_ids))
        cur.execute(f'DELETE FROM device_posts WHERE post_id IN ({ph})', old_ids)
        cur.execute(f'DELETE FROM device_item_posts WHERE post_id IN ({ph})', old_ids)
        cur.execute(f'DELETE FROM post_i18n WHERE post_id IN ({ph})', old_ids)
        cur.execute(f'DELETE FROM posts WHERE id IN ({ph})', old_ids)
    rows = cur.execute('SELECT slug,system_slug,name_zh,name_en,blurb_zh,blurb_en,body_zh,body_en '
                       'FROM cancer_types ORDER BY system_slug, sort').fetchall()
    cat_ids = dict(cur.execute('SELECT slug,id FROM categories').fetchall())
    d0 = date(2026, 6, 30)
    for idx, r in enumerate(rows):
        cslug, system, zh_name, en_name, bzh, ben, body_zh, body_en = r
        dt = (d0 - _td(days=2 * idx)).isoformat()
        read_min = max(2, len(body_zh or '') // 380 + 2)
        cur.execute('INSERT INTO posts(slug,date,category_id,image,featured,author,read_min,sort,active) '
                    'VALUES(?,?,?,?,?,?,?,?,1)',
                    (cslug, dt, cat_ids.get(system), _sys_img(system),
                     1 if cslug in CANCER_FEATURED else 0, '', read_min, idx))
        pid = cur.lastrowid
        cur.execute('INSERT INTO post_i18n(post_id,lang,title,excerpt,body) VALUES(?,?,?,?,?)',
                    (pid, 'zh', f'{zh_name}——概述与关键事实', bzh or '', body_zh or ''))
        cur.execute('INSERT INTO post_i18n(post_id,lang,title,excerpt,body) VALUES(?,?,?,?,?)',
                    (pid, 'en', f'{en_name}: Overview and Key Facts', ben or '', body_en or ''))
    cur.execute("INSERT INTO settings(key,lang,value) VALUES('posts_cancer_v1','en','done')")
    con.commit(); con.close()

migrate_v24()
migrate_cancer()
migrate_posts_cancer()


def migrate_radiotherapy():
    """V3.2：新增「放疗科普」专题——独立分类 + 6 篇科普文章（资料来自腾讯医典/
    科普中国/北京协和医院/《中国肿瘤患者管理核心科普知识(2026)》）。
    幂等：settings 标记 rt_v1，仅执行一次。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT value FROM settings WHERE key='rt_v1'")
    if cur.fetchone():
        con.close(); return
    # 1) 专题分类（仅作文章归属，不在肿瘤分类页展示）
    cur.execute('INSERT OR IGNORE INTO categories(slug,image,sort,active) VALUES(?,?,?,1)',
                ('radiotherapy', RT_IMG, 900))
    cat_id = cur.execute("SELECT id FROM categories WHERE slug='radiotherapy'").fetchone()[0]
    for lg, name, descr in (
            ('zh', '放疗科普', '放射治疗的患者教育专题：治疗流程、副作用管理、营养与常见问答。'),
            ('en', 'Radiotherapy Guide', 'Patient-education topics on radiotherapy: the treatment journey, side-effect care, nutrition and FAQs.')):
        cur.execute('INSERT OR IGNORE INTO category_i18n(cat_id,lang,name,descr) VALUES(?,?,?,?)',
                    (cat_id, lg, name, descr))
    # 2) 6 篇科普文章（日期取最近，排在博客列表前列）
    d0 = date(2026, 11, 28)
    for idx, art in enumerate(RT_POSTS):
        body_zh = art['body_zh'] or ''
        read_min = max(2, len(body_zh) // 380 + 2)
        dt = (d0 - _td(days=2 * idx)).isoformat()
        cur.execute('INSERT OR IGNORE INTO posts(slug,date,category_id,image,featured,author,read_min,sort,active) '
                    'VALUES(?,?,?,?,0,?,?,?,1)',
                    (art['slug'], dt, cat_id, RT_IMG, '', read_min, 1000 + idx))
        pid = cur.execute('SELECT id FROM posts WHERE slug=?', (art['slug'],)).fetchone()[0]
        cur.execute('INSERT OR IGNORE INTO post_i18n(post_id,lang,title,excerpt,body) VALUES(?,?,?,?,?)',
                    (pid, 'zh', art['title_zh'], art['exc_zh'], art['body_zh']))
        cur.execute('INSERT OR IGNORE INTO post_i18n(post_id,lang,title,excerpt,body) VALUES(?,?,?,?,?)',
                    (pid, 'en', art['title_en'], art['exc_en'], art['body_en']))
    cur.execute("INSERT INTO settings(key,lang,value) VALUES('rt_v1','en','done')")
    con.commit(); con.close()


def migrate_type_imgs():
    """V3.3：把癌症文章配图从"系统共用图"升级为"癌种专属图"
    （static/img/cancer-types/<slug>.png，抓取自 cancer.org 各类型页面的官方解剖插图，
    62/75 个癌种有专属图，其余回退系统图）。幂等：settings 标记 posts_img_v3；
    仅覆盖仍在使用系统图的文章，不覆盖后台自定义配图。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT value FROM settings WHERE key='posts_img_v3'")
    if cur.fetchone():
        con.close(); return
    img_dir = os.path.join(BASE, 'static', 'img', 'cancer-types')
    if os.path.isdir(img_dir):
        for slug in os.listdir(img_dir):
            if not slug.endswith('.png'):
                continue
            s = slug[:-4]
            cur.execute("UPDATE posts SET image=? WHERE slug=? AND image LIKE '/static/img/cancer-systems/%'",
                        (f'/static/img/cancer-types/{slug}', s))
    cur.execute("INSERT INTO settings(key,lang,value) VALUES('posts_img_v3','en','done')")
    con.commit(); con.close()


def migrate_type_imgs_v4():
    """V3.3 二次迁移：每个癌种一图——78 个癌种全部有专属文件
    （20 张 cancer.org 唯一官方图 + 58 张定制线稿 SVG）。
    覆盖所有仍在使用 cancer-systems/cancer-types 旧图的文章，不覆盖其他自定义配图。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT value FROM settings WHERE key='posts_img_v4'")
    if cur.fetchone():
        con.close(); return
    img_dir = os.path.join(BASE, 'static', 'img', 'cancer-types')
    files = {f[:-4]: ext for f in os.listdir(img_dir)
             for ext in [f[-4:]] if ext in ('.png', '.svg')}
    for slug, ext in files.items():
        cur.execute("UPDATE posts SET image=? WHERE slug=? AND image LIKE '/static/img/cancer-%'",
                    (f'/static/img/cancer-types/{slug}{ext}', slug))
    cur.execute("INSERT INTO settings(key,lang,value) VALUES('posts_img_v4','en','done')")
    con.commit(); con.close()


def migrate_posts_img_v5():
    """V12.1：癌种文章换科技感/学术氛围实拍图（webp/jpg 优先），放疗文章换设备实拍图。
    幂等：settings 标记 posts_img_v5。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT value FROM settings WHERE key='posts_img_v5'")
    if cur.fetchone():
        con.close(); return
    d_types = os.path.join(BASE, 'static', 'img', 'cancer-types')
    for (slug,) in cur.execute('SELECT slug FROM cancer_types').fetchall():
        img = None
        for ext in ('.webp', '.jpg', '.png'):
            if os.path.exists(os.path.join(d_types, slug + ext)):
                img = f'/static/img/cancer-types/{slug}{ext}'
                break
        if img:
            cur.execute("UPDATE posts SET image=? WHERE slug=? AND image LIKE '/static/img/cancer-%'",
                        (img, slug))
    # 放疗科普 6 篇 → 设备实拍图（突出科技感，每篇不同）
    rt_eq = {'what-is-radiotherapy': 'linac.webp',
             'radiotherapy-process': 'zap-x.webp',
             'radiotherapy-preparation': 'pet-ct.webp',
             'radiotherapy-side-effects': 'tomo.webp',
             'radiotherapy-nutrition': 'proton.webp',
             'radiotherapy-myths': 'gamma-knife.webp'}
    for slug, fn in rt_eq.items():
        if os.path.exists(os.path.join(BASE, 'static', 'img', 'equipment', fn)):
            cur.execute("UPDATE posts SET image=? WHERE slug=?",
                        (f'/static/img/equipment/{fn}', slug))
    cur.execute("INSERT INTO settings(key,lang,value) VALUES('posts_img_v5','en','done')")
    con.commit(); con.close()


migrate_radiotherapy()
migrate_video_column()
migrate_type_imgs()
migrate_type_imgs_v4()
migrate_posts_img_v5()


def migrate_posts_img_v6():
    """V12.2.15：4 篇放疗科普文图不符——营养/误区/准备/流程改用专属插图。
    必须在 v5 之后执行，并用独立标记保证幂等。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    cur.execute("SELECT value FROM settings WHERE key='posts_img_v6'")
    if cur.fetchone():
        con.close(); return
    mapping = {
        'radiotherapy-nutrition': 'radiotherapy-nutrition.webp',
        'radiotherapy-myths': 'radiotherapy-myths.webp',
        'radiotherapy-preparation': 'radiotherapy-preparation.webp',
        'radiotherapy-process': 'radiotherapy-journey.webp',
    }
    d = os.path.join(BASE, 'static', 'img', 'articles')
    for slug, fn in mapping.items():
        if os.path.exists(os.path.join(d, fn)):
            cur.execute('UPDATE posts SET image=? WHERE slug=?',
                        (f'/static/img/articles/{fn}', slug))
    cur.execute("INSERT INTO settings(key,lang,value) VALUES('posts_img_v6','en','done')")
    con.commit(); con.close()


migrate_posts_img_v6()


def migrate_videos():
    """V12.2.24：视频列表初始化——把已有短视频录入 videos 表，供首页预览与 /videos 列表使用。
    幂等：以 settings key 'videos_seed_v1' 标记，仅首次执行；之后由后台管理。"""
    con = sqlite3.connect(DB)
    cur = con.cursor()
    if cur.execute("SELECT 1 FROM settings WHERE key='videos_seed_v1'").fetchone():
        con.close(); return
    # 4 段微信短视频（走 mediaurl / GitHub），按原文件名时间戳排序（时长长的在前）
    seeds = [
        ('/static/uploads/videos/wx_camera_1793931689321.mp4', '0:07'),
        ('/static/uploads/videos/wx_camera_1793930416935.mp4', '0:04'),
        ('/static/uploads/videos/wx_camera_1793931879955.mp4', '0:04'),
        ('/static/uploads/videos/wx_camera_1793932644210.mp4', '0:01'),
    ]
    titles = {
        'zh': '工作片段', 'en': 'Clip', 'ru': 'Фрагмент', 'vi': 'Đoạn clip',
    }
    for idx, (fpath, dur) in enumerate(seeds):
        if not os.path.exists(os.path.join(BASE, fpath.lstrip('/'))):
            continue
        cur.execute('INSERT INTO videos(file,duration,sort,active) VALUES(?,?,?,1)',
                    (fpath, dur, idx))
        vid = cur.execute('SELECT last_insert_rowid()').fetchone()[0]
        for L, base in titles.items():
            title = f'{base} {idx+1}'
            cur.execute('INSERT INTO video_i18n(video_id,lang,title,descr) VALUES(?,?,?,?)',
                        (vid, L, title, ''))
    cur.execute("INSERT INTO settings(key,lang,value) VALUES('videos_seed_v1','en','done')")
    con.commit()
    con.close()


migrate_videos()

if __name__ == '__main__':
    from waitress import serve
    print('Perspective V2 running at http://localhost:8091  admin: /admin  pass: perspective2026')
    serve(app, host='0.0.0.0', port=8091)
