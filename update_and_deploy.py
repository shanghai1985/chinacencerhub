# -*- coding: utf-8 -*-
"""一键更新：重建静态站 → 校验 → git 提交 → 推送 → Cloudflare 自动部署。

日常用法（在网站目录下）：
    python update_and_deploy.py -m "新增文章：XXX"
    python update_and_deploy.py --no-push      # 只重建+提交，不推送

前置：
  1) 文章内容已写入 perspective.db 并导出 site-data/*.json
     （新文章可用工作区里的 publish_articles.py，按 slug 幂等写入）
  2) git 凭据已配置一次：git config --global credential.helper manager
     之后 push 会走 GitHub 登录（或凭据管理器记住的 PAT）
"""
import argparse
import os
import subprocess
import sys
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
PY = sys.executable


def run(args):
    print('>', ' '.join(args), flush=True)
    r = subprocess.run(args, cwd=BASE)
    if r.returncode != 0:
        sys.exit('FAILED: ' + ' '.join(args) + f' (exit {r.returncode})')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('-m', '--message', default='', help='提交说明')
    p.add_argument('--no-push', action='store_true', help='只重建并提交，不推送')
    a = p.parse_args()

    print('=== 1/4 重建静态站 ===')
    run([PY, 'build_static.py'])
    print('=== 2/4 校验静态站 ===')
    run([PY, 'verify_static.py'])
    print('=== 3/4 提交 ===')
    run(['git', 'add', '-A'])
    if subprocess.run(['git', 'diff', '--cached', '--quiet'], cwd=BASE).returncode == 0:
        print('无变更，跳过提交。')
        return
    msg = a.message or f'content update {datetime.now():%Y-%m-%d %H:%M}'
    run(['git', 'commit', '-m', msg])
    print('=== 4/4 推送 ===')
    if a.no_push:
        print('已按 --no-push 跳过推送。需要时执行 git push origin main')
    else:
        run(['git', 'push', 'origin', 'main'])
        print('\n推送完成。Cloudflare Pages 会自动重新部署，稍后检查线上页面。')


if __name__ == '__main__':
    main()
