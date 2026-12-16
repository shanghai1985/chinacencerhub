# -*- coding: utf-8 -*-
"""verify_static.py — 静态站生成后的自检脚本。

用法:
    python verify_static.py                 # 检查同目录下的 static-site
    python verify_static.py 某个目录        # 指定输出目录

检查项: 关键文件、四语、域名、语言切换脚本、订阅/搜索降级、
        302 跳转页、越南语误译路径、站内链接死链。
"""
import os, re, glob, sys, collections

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), 'static-site')
os.chdir(ROOT)

htmls = glob.glob('**/*.html', recursive=True)
print('输出目录:', ROOT)
print('HTML 文件数:', len(htmls))

NEED = ['index.html', 'index.en.html', 'index.ru.html', 'index.vi.html',
        'search.html', '404.html', 'sitemap.xml', 'robots.txt', 'favicon.ico',
        'static/style.css', 'static/app.js',
        'static/subtitles/intro-zh.vtt', 'static/subtitles/intro-en.vtt',
        'static/subtitles/intro-ru.vtt', 'static/subtitles/intro-vi.vtt']
miss_files = [n for n in NEED if not os.path.exists(n)]
print('缺失关键文件:', miss_files or '无')

OLD = 'leads-larry-lease-cuisine.trycloudflare.com'
NEW = 'chinacancerhub.com'
PH = 'YOUR-SITE.pages.dev'
old_hits = new_hits = ph_hits = bad_vi = no_inj = sub_left = srch_left = mailto = 0
no_inj_files = []
for f in htmls:
    s = open(f, encoding='utf-8', errors='ignore').read()
    old_hits += s.count(OLD)
    new_hits += s.count(NEW)
    ph_hits += s.count(PH)
    # 只匹配被误译的「路径」本身，不能只搜 tĩnh（越南语正文里是正常词）
    if '/ tĩnh/' in s or '♪ run rẩy' in s:
        bad_vi += 1
    if 'static lang switch' not in s:
        no_inj += 1
        no_inj_files.append(f)
    sub_left += s.count('/subscribe')
    srch_left += s.count('action="/search"')
    mailto += s.count('mailto:')
print('旧隧道域名残留:', old_hits, '| 占位域名残留:', ph_hits,
      '| 正式域名 chinacancerhub.com 出现:', new_hits)
print('越南语误译图片路径残留:', bad_vi)
print('未注入语言切换脚本(辅助页可忽略):', no_inj, no_inj_files[:5])
print('未降级的订阅表单:', sub_left, '| 未降级的搜索表单:', srch_left,
      '| mailto 按钮数:', mailto)

home = open('index.html', encoding='utf-8').read()
print('中文回落 index.html 逻辑:', 'code === DEF' in home)
print('未覆盖语言记忆:', "setItem('pp_lang', LANG)" not in home)

p = 'category/radiotherapy/index.html'
if os.path.exists(p):
    m = re.search(r'url=([^"\s>]+)', open(p, encoding='utf-8').read())
    print('302 跳转页:', p, '->', m.group(1) if m else '?')
else:
    print('302 跳转页缺失:', p)

for lg in ['zh', 'en', 'ru', 'vi']:
    f = 'index.html' if lg == 'zh' else 'index.%s.html' % lg
    t = open(f, encoding='utf-8').read()
    c = re.search(r'rel="canonical" href="([^"]+)"', t)
    h = re.search(r'<html lang="([^"]+)"', t)
    print('  %s: html.lang=%s canonical=%s' % (
        lg, h.group(1) if h else '?', c.group(1) if c else '?'))


def resolve(u):
    rel = u.split('?')[0].split('#')[0].lstrip('/')
    if not rel:
        rel = 'index.html'
    if os.path.isfile(rel):
        return True
    if os.path.isfile(os.path.join(rel, 'index.html')):
        return True
    return False


broken = collections.Counter()
for f in htmls:
    s = open(f, encoding='utf-8', errors='ignore').read()
    for u in re.findall(r'(?:href|src|action)="([^"]+)"', s):
        if not u.startswith('/'):
            continue
        if u.startswith(('/setlang/', '/admin', '/subscribe')):
            continue
        if u == '/search' or u.startswith('/search?'):
            continue
        if "'" in u:  # search.html 里的 JS 字符串拼接，非真实链接
            continue
        if not resolve(u):
            broken[u] += 1
print('死链目标数:', len(broken), '| 坏引用数:', sum(broken.values()))
for u, c in broken.most_common(15):
    print('   ', c, u)

ok = (not miss_files and old_hits == 0 and ph_hits == 0 and new_hits > 0
      and bad_vi == 0 and sub_left == 0 and srch_left == 0
      and 'code === DEF' in home
      and "setItem('pp_lang', LANG)" not in home
      and len(broken) == 0)
print('\n结论:', 'PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
