# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 仓库性质

这是一个**纯 Markdown 配置仓库**，用于管理 Claude Code（及 Cursor）的 AI 智能体（Agents）和技能（Skills）定义。没有构建、测试或 lint 命令 —— "代码" 就是提示词文件本身，验证方式是确认 frontmatter 格式正确、描述能准确触发、团队编排中的角色引用（subagent_type）都能对应到实际存在的文件。

## 目录与组织方式

- `agents/*.md` — 智能体定义，扁平存放，每个文件一个智能体
- `skills/` — 技能定义，两种格式并存：
  - 扁平单文件：`skills/xxx-operator.md`（如 mysql-operator、redis-operator）
  - 文件夹形式：`skills/xxx-operator/SKILL.md` + `scripts/`（带可执行 Python 脚本时使用，如 file-operator、java-operator）
- `.cursor/agents/` — 按需从 `agents/` 同步到 Cursor 的子智能体（当前仅 code-team）
- `README.md` — **主索引**，新增/修改/删除任何 agent 或 skill 时都必须同步更新其中的表格和使用指南

## 核心架构概念

### 命名前缀即团队归属

agent 文件名前缀标识所属团队，这是理解整个仓库的关键：

- `media-*` — 矩阵运营内容团队（第三方媒体平台文章生产）
- `video-*` — 媒体视频团队（抖音/视频号/快手/B站）
- `code-*` — 编程团队（软件开发流程）
- 无前缀 — 通用角色（git-manager、prompt-architect、agent-soul）

### 团队编排器模式

三个团队各有一个**编排器 agent**（`code-team`、`media-team`、`video-team`），它们不亲自干活，而是按固定流程调用团队内其他角色并汇总结果。编排器文件中用表格维护"角色 → subagent_type → 职责"映射 —— **修改角色名或新增角色时，必须同步更新对应编排器文件中的这张表和调用顺序说明**。

- 视频团队**复用**媒体团队的中台角色（media-chief-editor、media-trend-scout、media-topic-strategist、media-research-analyst），不重复定义
- 编程团队的入口顺序：code-team → code-solution-consultant（按需）→ code-project-manager → code-tech-director（按需）→ 前后端并行 → code-qa-engineer → git-manager（按需）

### Frontmatter 约定

```yaml
---
name: agent-name          # 必须与文件名一致（不含 .md）
description: |
  一句话简介 - 补充说明
  （空行）
  核心能力：
  - 能力1
  （空行）
  使用场景：
  - "用户可能说的话" → 动作1 + 动作2
model: sonnet             # agent 文件有，skill 文件可省略
color: blue
---
```

`description` 中的**使用场景是触发匹配的关键**：引号内写用户可能的自然语言表达，箭头后写该 agent 会执行的动作组合。编排器类 agent 的 description 必须体现"编排"定位而非具体执行。

### 正文结构约定

agent 正文通常遵循：你是 **XX**（角色定位）→ 核心定位 → 工作边界（负责/不负责）→ 默认工作方式 → 输出要求。团队角色正文中用反引号引用其他 agent（如 `code-project-manager`），这些引用名必须与实际 agent 的 name 一致。

## 新增/修改时的检查清单

1. 文件名、frontmatter 的 `name`、README 表格中的链接三者一致
2. 如果角色属于某个团队，检查对应编排器文件是否需要更新引用表和流程说明
3. 如果其他 agent 的正文引用了这个角色（反引号形式），确认引用名仍然有效
4. 更新 README.md 末尾的"最后更新"日期

## 注意事项

- `.gitignore` 排除了 `.claude/`、`.cursor/`、`.agents/` —— 尽管 README 提及这些目录，它们的内容不入库；入库的只有 `agents/`、`skills/`、`.cursor/agents/` 等显式提交的内容（注意 `.cursor/` 整体被忽略但已有文件已被跟踪）
- 全部内容使用中文编写（全局规则要求）
