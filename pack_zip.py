# -*- coding: utf-8 -*-
"""pack_zip.py — 把 static-site 打包成可直接上传 Cloudflare Pages 的压缩包。
压缩包根目录直接是 index.html（Cloudflare Direct Upload 要求）。
"""
import os, shutil

BASE = os.path.dirname(os.path.abspath(__file__))
root = os.path.join(BASE, 'static-site')
out = os.path.abspath(os.path.join(BASE, '..', '静态站-Cloudflare上传包'))

shutil.make_archive(out, 'zip', root_dir=root)
z = out + '.zip'
print('ZIP updated:', z)
print('Size:', round(os.path.getsize(z) / 1024 / 1024, 1), 'MB')
