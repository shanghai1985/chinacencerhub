# AGENTS.md — Perspective 放疗科普网站（供 Codex / 其他 AI 代理使用）

本文件是给 AI 编码代理（如 OpenAI Codex CLI）的项目说明。WorkBuddy 是本站的
主要开发者；Codex 的职责是**独立检查与提出修改意见**，不做直接修改。

## 项目概况

- 技术栈：Flask + SQLite + Jinja2（本地患者教育科普站，中文为主、双语）
- 运行：`python app.py` → http://localhost:8091/  后台 /admin（密码 perspective2026）
- 结构：`app.py`（路由+迁移）、`templates/`、`static/`、`cancer_types_data.py`、
  `cancer_content_data.py`、`rt_content_data.py`（数据文件）
- 当前版本：V11.30.11.08（见 VERSION.txt）

## 如何启动与检查

```bash
# 启动（如未运行）
python app.py   # 监听 8091

# 全站体检（WorkBuddy 提供的检查脚本，纯标准库）
python "C:/Users/yushanghai/.workbuddy/skills/site-check/scripts/site_check.py" \
  --base http://localhost:8091 --crawl --limit 250 --out codex-review/site-report.md

# 无障碍/SEO 深度检查（可选，来自 GitHub skills）
# 仓库：https://github.com/Community-Access/accessibility-agents
#   skills/link-checker/SKILL.md          链接文案规范（WCAG 2.4.4）
#   skills/kb-lighthouse-scanner/SKILL.md Lighthouse 审计项与权重映射
#   skills/web-accessibility-wizard/SKILL.md 分阶段审计流程
# 本地参考副本：C:/Users/yushanghai/.workbuddy/skills/site-check/references/
```

## 检查范围与标准

按以下优先级检查，每条给出严重级别（critical/serious/moderate/minor）：

1. **链接健康**：死链、模糊链接文案（"点击这里/更多/read more"）、无 href 的 `<a>`
2. **图片可访问性**：img 缺 alt、图片 404
3. **SEO 元信息**：title / html lang / meta viewport / meta description / 标题层级
4. **内容质量**：中文文案错别字、术语不一致（如"放疗/放射治疗"混用）、
   医学表述风险（需标注"内容仅供参考"的段落）
5. **响应式**：320/768px 视口横向溢出、图片变形
6. **性能**：未压缩大图（>500KB）、重复资源

**注意**：不要修改任何文件。检查是只读的。

## 输出约定（关键）

把所有修改意见写入 `codex-review/<YYYY-MM-DD>-review.md`，格式：

```markdown
# 网站检查报告 <日期>
## 摘要
- 检查页面数 / 发现问题数 / 分级统计
## 问题清单
| # | 级别 | 页面/位置 | 检查项 | 问题描述 | 建议修改 |
|---|------|----------|--------|----------|----------|
| 1 | serious | /blog/xxx | vague-link | ... | 把"更多"改为具体标题 |
```

每条建议要**具体到可执行**（改哪个文件/哪个模板/加什么 CSS），因为
WorkBuddy 会直接按清单逐条落实。

## 闭环流程

1. Codex：启动站点 → 跑体检 → 写 `codex-review/<日期>-review.md`
2. 用户：在 WorkBuddy 里说「读取 codex-review/<日期>-review.md 并修复」
3. WorkBuddy：逐条修复 → 保存新版本 → 在报告末尾追加「处理结果」段落
4. Codex：下次复检，确认问题归零
