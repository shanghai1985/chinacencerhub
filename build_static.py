# -*- coding: utf-8 -*-
"""
build_static.py — 把 Flask 动态站渲染成 Cloudflare Pages 静态站。

用法:
    python build_static.py                # 输出到 ./static-site
    python build_static.py --site-url https://your.pages.dev

产物:
    static-site/
      index.html                 默认语言(中文)首页
      index.zh.html / index.en.html / index.ru.html / index.vi.html   首页四语
      blog/index*.html, blog/<slug>/index*.html ...  每个逻辑页面四语
      static/...                 原样复制(图片/视频/字幕/字体/CSS/JS)
      robots.txt, sitemap.xml, favicon.ico, 404.html

语言切换: 网址不变, JS fetch 同目录 index.<lang>.html 并整页替换, localStorage 记忆。
"""
import os, sys, re, json, shutil, argparse, sqlite3
from urllib.parse import urlparse

BASE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE)
os.environ.setdefault('SITE_URL', '')  # 由命令行覆盖

import app as site

LANGS = ['zh', 'en', 'ru', 'vi']
DEFAULT = 'zh'  # 静态站默认落地语言（index.html 即中文）

# ---------------------------------------------------------------- 参数
def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--site-url', default='', help='正式域名，如 https://your.pages.dev；留空则读取后台 site_url')
    p.add_argument('--out', default=os.path.join(BASE, 'static-site'), help='输出目录')
    return p.parse_args()

ARGS = parse_args()

def site_url():
    u = (ARGS.site_url or '').strip().rstrip('/')
    if u:
        return u
    # 退回后台设置里的 site_url（若为空则用占位，部署时替换）
    try:
        c = sqlite3.connect(site.DB)
        r = c.execute("SELECT value FROM settings WHERE key='site_url' AND lang=?", (site.DEFAULT_LANG,)).fetchone()
        c.close()
        if r and r[0] and r[0].strip().startswith('http'):
            return r[0].strip().rstrip('/')
    except Exception:
        pass
    return 'https://YOUR-SITE.pages.dev'

SITE_URL = site_url()
# 关键：让 app.py 的 site_url() 在渲染请求时返回同一个域名，
# 否则 canonical / og:url / JSON-LD 会写成后台里残留的旧隧道域名。
os.environ['SITE_URL'] = SITE_URL

# ---------------------------------------------------------------- 页面清单
def collect_paths():
    """返回 [(输出相对目录, 请求路径), ...]，重复语言由渲染时加 ?lang= 处理。"""
    c = sqlite3.connect(site.DB)
    c.row_factory = sqlite3.Row
    pages = []
    # 固定页
    for d, route in [
        ('', '/'), ('blog', '/blog'), ('videos', '/videos'),
        ('categories', '/categories'), ('radiotherapy', '/radiotherapy'),
        ('about', '/about'), ('privacy', '/privacy'), ('terms', '/terms'),
        ('editorial-policy', '/editorial-policy'),
    ]:
        pages.append((d, route))
    # 文章
    for r in c.execute("SELECT slug FROM posts WHERE active=1"):
        pages.append(('blog/' + r['slug'], '/blog/' + r['slug']))
    # 分类（排除 __cancer 前缀）
    for r in c.execute("SELECT slug FROM categories WHERE active=1 AND slug NOT LIKE '\\_\\_cancer%' ESCAPE '\\'"):
        pages.append(('category/' + r['slug'], '/category/' + r['slug']))
    # 癌种
    for r in c.execute("SELECT slug FROM cancer_types"):
        pages.append(('cancer/' + r['slug'], '/cancer/' + r['slug']))
    # 设备详情 + 子项
    from equipment_data import DEVICES
    for d in DEVICES:
        slug = d['slug']
        pages.append(('equipment/' + slug, '/equipment/' + slug))
        for i in range(1, len(d.get('items', [])) + 1):
            pages.append(('equipment/%s/item/%d' % (slug, i), '/equipment/%s/item/%d' % (slug, i)))
    c.close()
    # 去重保序
    seen, out = set(), []
    for d, route in pages:
        if d not in seen:
            seen.add(d); out.append((d, route))
    return out

# ---------------------------------------------------------------- 后处理
INJECT_TPL = r'''
<!-- ===== static lang switch (auto-generated) ===== -->
<script>
(function(){
  var LANGS = %s, DEF = %s, LANG = %s;
  // 不在这里写 localStorage：只在用户主动切换时记录，避免覆盖语言记忆
  // 记录当前逻辑目录（url 不变，语言切换靠 fetch index.<lang>.html）
  function targetUrl(code){
    var base = location.pathname.replace(/index\.[a-z]{2}\.html$/, '');
    if(base.charAt(base.length-1) !== '/') base += '/';
    // 默认语言(zh)只有 index.html，不存在 index.zh.html
    return base + (code === DEF ? 'index.html' : 'index.' + code + '.html');
  }
  function apply(code){
    if(code === LANG) return;
    fetch(targetUrl(code), {cache:'no-store'}).then(function(r){
      if(!r.ok) throw new Error('no lang file');
      return r.text();
    }).then(function(html){
      try{ localStorage.setItem('pp_lang', code); }catch(e){}
      document.open(); document.write(html); document.close();
    }).catch(function(){ console.warn('lang switch failed', code); });
  }
  // 拦截顶部/移动菜单里的语言按钮
  document.addEventListener('click', function(e){
    var a = e.target.closest('.lang-pill a, .menu-langs a');
    if(!a) return;
    var href = a.getAttribute('href') || '';
    var m = href.match(/\/setlang\/([a-z]{2})/);
    if(!m) return;
    e.preventDefault();
    apply(m[1]);
  }, true);
  // 首次进入：若 localStorage 有语言记忆且与当前不同，自动切到记忆语言
  try{
    var want = localStorage.getItem('pp_lang');
    if(want && LANGS.indexOf(want) >= 0 && want !== LANG) apply(want);
  }catch(e){}
})();
</script>
'''

def postprocess(html, lang):
    # 注入语言切换脚本（放在 </body> 前，保证 DOM 就绪）
    inj = INJECT_TPL % (json.dumps(LANGS), json.dumps(DEFAULT), json.dumps(lang))
    if '</body>' in html:
        html = html.replace('</body>', inj + '\n</body>', 1)
    else:
        html += inj
    # 订阅表单：静态站无后端，改为 mailto 提示（保留样式）
    html = re.sub(r'<form action="/subscribe"[^>]*>.*?</form>',
                  '<form class="nl-form" onsubmit="return false"><input type="email" placeholder="Email" aria-label="email">'
                  '<button type="button" onclick="location.href=\'mailto:yushanghai2001@gmail.com?subject=Subscribe\'">Subscribe</button></form>',
                  html, flags=re.S)
    # 搜索表单：改为站内静态搜索（跳转 search.html 并带 q）
    html = html.replace('<form class="search-pill" action="/search" method="get">',
                        '<form class="search-pill" action="/search.html" method="get">')
    return html

# ---------------------------------------------------------------- 主流程
REDIRECT_TPL = '''<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0;url=%s">
<title>Redirecting…</title></head><body><p>Redirecting… <a href="%s">Continue</a></p></body></html>'''

def render_one(client, route, lang):
    resp = client.get(route, query_string={'lang': lang})
    if resp.status_code == 200:
        return resp.get_data(as_text=True)
    loc = resp.headers.get('Location', '')
    if resp.status_code in (301, 302, 307, 308) and loc.startswith('/'):
        # 静态站不会自动跟随 302，生成一个跳转页保证站内链接不断
        p = urlparse(loc).path or '/'
        if not p.endswith('/'):
            p += '/'
        return REDIRECT_TPL % (lang, p, p)
    print('  ! %s [%s] -> %d' % (route, lang, resp.status_code))
    return None

def build():
    out = ARGS.out
    if os.path.abspath(out) == os.path.abspath(BASE):
        raise SystemExit('refuse to write into source dir')
    os.makedirs(out, exist_ok=True)

    # 复制静态资源（增量覆盖，不做整目录删除，避免误删/触发批量删除保护）
    shutil.copytree(os.path.join(BASE, 'static'), os.path.join(out, 'static'),
                    dirs_exist_ok=True)
    print('copied static/')

    app = site.app
    app.config['SERVER_NAME'] = None
    client = app.test_client()

    pages = collect_paths()
    print('pages (logic):', len(pages), '| langs:', LANGS)

    total = 0
    for d, route in pages:
        outdir = os.path.join(out, d) if d else out
        os.makedirs(outdir, exist_ok=True)
        for lang in LANGS:
            html = render_one(client, route, lang)
            if html is None:
                continue
            html = postprocess(html, lang)
            fname = 'index.html' if lang == DEFAULT else 'index.%s.html' % lang
            with open(os.path.join(outdir, fname), 'w', encoding='utf-8') as f:
                f.write(html)
            total += 1
        print('  ✓', route or '/')

    # robots.txt / sitemap.xml / favicon
    with open(os.path.join(out, 'robots.txt'), 'w', encoding='utf-8') as f:
        f.write('User-agent: *\nAllow: /\nDisallow: /static/\n\nSitemap: %s/sitemap.xml\n' % SITE_URL)
    # favicon.ico 位于 static/img，根路径也放一份
    fav = os.path.join(BASE, 'static', 'img', 'favicon.ico')
    if os.path.exists(fav):
        shutil.copy(fav, os.path.join(out, 'favicon.ico'))

    # sitemap（所有逻辑页 × 默认语言规范链接）
    from datetime import date
    today = date.today().isoformat()
    urls = [SITE_URL + '/' + (d + '/' if d else '') for d, _ in pages]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in dict.fromkeys(urls):
        sm.append('  <url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, today))
    sm.append('</urlset>')
    with open(os.path.join(out, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(sm))

    # 静态搜索页
    build_search(client, out)

    # 404
    with open(os.path.join(out, '404.html'), 'w', encoding='utf-8') as f:
        f.write('<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width,initial-scale=1">'
                '<title>404</title><link rel="stylesheet" href="/static/style.css"></head>'
                '<body style="text-align:center;padding:80px 20px"><h1>404</h1>'
                '<p>页面不存在 · Page not found</p><a href="/">Home</a></body></html>')

    print('\nDONE. html files:', total, '| output:', out)

def build_search(client, out):
    """生成一个纯前端搜索页：数据来自后台全部文章的标题/摘要/正文。"""
    c = sqlite3.connect(site.DB)
    c.row_factory = sqlite3.Row
    idx = []
    for r in c.execute("SELECT slug, image FROM posts WHERE active=1 ORDER BY date DESC"):
        item = {'slug': r['slug']}
        for lang in LANGS:
            i = c.execute('SELECT title,excerpt FROM post_i18n WHERE post_id=(SELECT id FROM posts WHERE slug=?) AND lang=?',
                          (r['slug'], lang)).fetchone()
            if not i:
                i = c.execute('SELECT title,excerpt FROM post_i18n WHERE post_id=(SELECT id FROM posts WHERE slug=?) AND lang=?',
                              (r['slug'], site.DEFAULT_LANG)).fetchone()
            item[lang] = {'t': (i['title'] if i else r['slug']), 'd': (i['excerpt'] if i else '')}
        idx.append(item)
    c.close()
    html = '''<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Search · Perspective</title><link rel="stylesheet" href="/static/style.css">
<style>body{max-width:760px;margin:0 auto;padding:24px 18px;font-family:inherit}
.sr-in{width:100%;padding:12px 14px;font-size:16px;border:1px solid #ccc;border-radius:8px}
.sr-item{display:block;padding:14px 0;border-bottom:1px solid #eee;color:inherit;text-decoration:none}
.sr-item h3{margin:0 0 4px;font-size:16px}.sr-item p{margin:0;color:#666;font-size:14px}</style></head>
<body><a href="/">← Home</a><h1>Search</h1>
<input id="q" class="sr-in" placeholder="Search articles..." autofocus>
<div id="res"></div>
<script>var IDX=__SEARCH_INDEX__;var L=(localStorage.getItem('pp_lang')||'zh');
function esc(s){return (s||'').replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function run(){var q=document.getElementById('q').value.trim().toLowerCase();
var box=document.getElementById('res');if(!q){box.innerHTML='';return}
var hit=IDX.filter(function(it){var d=it[L]||it.zh;return (d.t+' '+d.d).toLowerCase().indexOf(q)>=0});
box.innerHTML='<p>'+hit.length+' result(s)</p>'+hit.map(function(it){var d=it[L]||it.zh;
return '<a class="sr-item" href="/blog/'+it.slug+'/"><h3>'+esc(d.t)+'</h3><p>'+esc(d.d)+'</p></a>'}).join('')}
document.getElementById('q').addEventListener('input',run);
var m=location.search.match(/[?&]q=([^&]*)/);if(m){document.getElementById('q').value=decodeURIComponent(m[1]);run()}
</script></body></html>'''.replace('__SEARCH_INDEX__',
                                   json.dumps(idx, ensure_ascii=False))
    with open(os.path.join(out, 'search.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    print('  ✓ search.html (front-end search)')

if __name__ == '__main__':
    build()
