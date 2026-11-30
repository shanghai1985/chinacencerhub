# GitHub + Cloudflare 部署指南

本站数据的设计目标是：**代码与数据进 GitHub，图片/视频走 Cloudflare 加速，
国内访问稳定**。

## 一、数据如何保存（GitHub 友好）

站点内容分为两层：

| 层 | 位置 | 用途 |
|---|------|------|
| 运行层 | `perspective.db`（SQLite） | 本地 Flask 服务实时读写 |
| 导出层 | `site-data/*.json` | 静态数据快照，可直接提交 GitHub |

后台「概览 → ⬇ 导出 GitHub 数据包」（即 `/admin/export`）一键生成：

- `site-data/posts.json` + `post_i18n.json` — 全部文章（含视频路径）
- `site-data/categories.json` / `category_i18n.json` — 分类
- `site-data/cancer_types.json` — 78 癌种
- `site-data/settings.json` — 站点文案/联系方式/CDN 配置
- `site-data/media-manifest.json` — 全部媒体文件相对路径清单

图片与视频本身就在仓库里（`static/img/`、`static/uploads/`），git 直接跟踪。

**上传 GitHub**（在站点目录）：

```bash
git add -A && git commit -m "content update"
git remote add origin https://github.com/<你>/<仓库>.git
git push -u origin main
```

建议只把 `site-data/`、`static/`、`templates/`、`app.py`、数据 py 文件提交；
`perspective.db` 可忽略（它可由 site-data 重建）。

## 二、图片/视频走 Cloudflare（国内加速）

### 方案 A：Cloudflare Pages（推荐，免费，最简单）

媒体目录 `static/` 是纯静态文件，直接部署：

```bash
npm install -g wrangler
wrangler login
cd perspective-site-V12.1.6.36/static
wrangler pages deploy . --project-name=perspective-media
```

得到域名如 `https://perspective-media.pages.dev`。

然后在 **后台 → 站点文案 → 媒体 CDN（Cloudflare）** 填入该域名。
之后前台所有图片/视频自动变为 `https://perspective-media.pages.dev/static/img/...`
输出——Cloudflare 在国内有节点，加载稳定。

### 方案 B：Cloudflare R2 对象存储（媒体多/视频大时）

```bash
wrangler r2 bucket create perspective-media
wrangler r2 object put perspective-media/img --file=static/img --remote
# 或用 r2-browser / S3 API 批量同步 static/ 目录
# 绑定自定义域或使用 r2.dev 公开访问域
```

同样把公开域名填入「媒体基础 URL」。

### 更新流程（日常）

1. 后台改文章 / 上传视频 / 换图
2. 点「导出 GitHub 数据包」→ 提交并 push GitHub
3. `wrangler pages deploy static/ --project-name=perspective-media`（同步新媒体到 Cloudflare）

本地站不受影响（media_base_url 留空时全部走本地 8091）。
