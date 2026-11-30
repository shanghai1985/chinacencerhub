# codex-review/ — Codex 与 WorkBuddy 的检查意见交接目录

本目录是「Codex 检查 → WorkBuddy 修改」闭环的文件交接区。

## 文件命名

- `YYYY-MM-DD-review.md` — Codex 的检查报告（修改意见清单）
- `YYYY-MM-DD-review.done.md` — WorkBuddy 处理完后，在原报告基础上
  追加「处理结果」段落的存档（每条标注：✅已修复 / ⏭️建议不采纳+原因 / 🔜列入下版）

## Codex 使用方法（在站点目录运行 codex 即可）

```bash
cd C:/Users/yushanghai/WorkBuddy/2026-11-17-14-17-08/perspective-site-v23-run/perspective-site-V2.3
codex
```

Codex 会自动读取同目录 AGENTS.md，按其中的检查范围与输出约定执行。
如需引用 GitHub 上的检查 skill，先克隆：

```bash
git clone https://github.com/Community-Access/accessibility-agents.git _agents-skills
```

AGENTS.md 已写明各 SKILL.md 的路径与用途。

## WorkBuddy 使用方法

修复完成后，在 WorkBuddy 对话中说：

> 读取 codex-review/<日期>-review.md，逐条修复并把处理结果写回 .done.md 存档
