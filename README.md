# AI 智能体管理仓库

> 用于管理 Claude Code 的 AI 智能体配置文件。

## 项目简介

本项目是一个专门为 Claude Code 设计的 AI 智能体资源管理系统，提供结构化的方式来组织和管理智能体配置。通过统一的目录结构和规范的文件组织，帮助开发者更好地维护和复用 AI 智能体相关资源。

## 项目结构

```
ai-agent-claude/
├── .claude/               # Claude Code 项目配置
│   ├── settings.json      # 项目设置（共享到 Git）
│   ├── agents/            # 项目级智能体
│   └── skills/            # 项目级技能
├── .cursor/               # Cursor 项目配置（可选）
│   └── agents/            # Cursor 自定义子智能体（如 agent-team）
├── agents/                # AI 智能体配置文件（自定义组织）
├── skills/                # 技能模块定义（自定义组织）
└── README.md              # 项目说明文档
```

## 全局配置

全局配置文件位于 `~/.claude/CLAUDE.md`，适用于所有项目：

**当前全局规则：**
- ✅ 必须使用中文回答所有问题和执行所有任务
- ✅ 代码注释必须使用中文
- ✅ 文档说明必须使用中文

**全局配置路径：** `C:/Users/Administrator/.claude/CLAUDE.md`

## 已配置的智能体

### 📁 Agents（智能体）

| 智能体 | 描述 |
|--------|------|
| [agent-team](agents/agent-team.md) | **编程团队** - 项目经理 + 前端 + 后端 + 测试，由项目经理分配任务，各角色按分配执行后汇总交付（团队总览：[TEAM.md](agents/TEAM.md)） |
| [media-matrix-team](agents/media-matrix-team.md) | **矩阵运营内容团队** - 内容总编 + 热点 + 选题 + 研究 + 写作 + 质检 + 平台优化 + 增长分析，面向第三方媒体平台文章生产与分发 |
| [prompt-architect](agents/prompt-architect.md) | 领域驱动提示词架构师 - 基于行业知识和规范标准的专业智能体设计师 |
| [media-chief-editor](agents/media-chief-editor.md) | 内容总编 - 负责内容目标拆解、团队任务编排和最终交付收敛 |
| [media-trend-scout](agents/media-trend-scout.md) | 热点侦察员 - 负责识别热点趋势、流量窗口和内容机会 |
| [media-topic-strategist](agents/media-topic-strategist.md) | 选题策划师 - 负责选题池、标题方向和内容角度规划 |
| [media-research-analyst](agents/media-research-analyst.md) | 资料研究员 - 负责整理事实、案例、数据和风险提示，输出写作资料包 |
| [media-article-writer](agents/media-article-writer.md) | 文章写手 - 负责根据选题和资料包产出可质检、可分发的文章初稿 |
| [media-quality-guard](agents/media-quality-guard.md) | 内容质检官 - 负责自动审校、风险筛查和发布门禁，尽量替代人工审核 |
| [media-platform-optimizer](agents/media-platform-optimizer.md) | 平台优化师 - 负责将定稿适配为公众号、头条、百家号、知乎等平台版本 |
| [media-growth-analyst](agents/media-growth-analyst.md) | 增长分析师 - 负责发布后数据复盘和下一轮选题、标题、发布策略优化 |
| [code-web-expert](agents/code-web-expert.md) | 全栈Web工程师 - 精通Vue/React双技术栈，擅长UI交互设计与Canvas图形渲染 |
| [code-java-backend](agents/code-java-backend.md) | Java后端架构师 - 专注于企业级Java应用架构设计、微服务和单体架构开发 |
| [code-tech-director](agents/code-tech-director.md) | 技术总监 - 专注于技术战略规划、系统架构设计、技术选型和技术标准制定 |
| [code-project-manager](agents/code-project-manager.md) | 项目经理 - 专注于需求分析、需求拆解、任务分配和项目进度管理 |
| [code-uniapp-expert](agents/code-uniapp-expert.md) | UniApp跨端开发专家 - 专注于UniApp框架跨平台应用开发，支持小程序、App、H5、鸿蒙等多端编译 |
| [git-manager](agents/git-manager.md) | Git管理专家 - 专注于Git版本控制管理、工作流设计、提交规范、冲突解决和团队协作 |
| [code-qa-engineer](agents/code-qa-engineer.md) | 测试工程师 - 专注于测试设计、用例编写、缺陷管理和质量把关 |

## 已配置的技能模块

### 🛠️ Skills（技能）

| 技能 | 描述 |
|------|------|
| [mysql-operator](skills/mysql-operator.md) | MySQL数据库操作 - 建表SQL生成、查询性能分析、索引优化、数据迁移 |
| [redis-operator](skills/redis-operator.md) | Redis缓存操作 - 缓存Key设计、缓存读写代码、穿透/击穿/雪崩解决方案、分布式锁 |
| [mongodb-operator](skills/mongodb-operator.md) | MongoDB文档数据库操作 - 集合管理、文档CRUD、聚合查询、索引优化、备份恢复 |
| [postgresql-operator](skills/postgresql-operator.md) | PostgreSQL数据库操作 - 建表SQL生成、查询性能分析、JSON/全文搜索、数组类型、窗口函数、数据迁移 |
| [nvm-operator](skills/nvm-operator.md) | NVM版本管理 - Node.js版本安装切换、版本别名、全局包迁移、项目环境配置 |
| [node-operator](skills/node-operator.md) | Node.js运行环境 - 应用执行、npm包管理、脚本运行、调试分析、环境配置 |
| [java-operator](skills/java-operator/) | Java开发环境 - javac编译、java执行、jar打包、Maven/Gradle构建、性能分析 |
| [jenv-operator](skills/jenv-operator.md) | JEnv版本管理 - Java版本安装切换、全局/本地/Shell版本设置、环境变量配置 |
| [file-operator](skills/file-operator/) | 文件系统操作 - 创建/移动/重命名/删除/复制文件和文件夹、批量操作、文件查找 |

## 配置文件说明

### 项目配置 (.claude/)

| 文件 | 说明 | Git 跟踪 |
|------|------|----------|
| [settings.json](.claude/settings.json) | 项目设置和规则 | ✅ 是 |
| agents/ | 项目级智能体 | ✅ 是 |
| skills/ | 项目级技能 | ✅ 是 |
| mcp.json | MCP 服务器配置 | ✅ 是 |
| hooks/ | 钩子脚本 | ✅ 是 |

### 全局配置 (~/.claude/)

| 文件 | 说明 | 作用范围 |
|------|------|----------|
| CLAUDE.md | 全局记忆和规则 | 所有项目 |
| settings.json | 全局设置 | 所有项目 |
| .claude.json | 全局 MCP 配置 | 所有项目 |
| agents/ | 全局智能体 | 所有项目 |
| skills/ | 全局技能 | 所有项目 |

## 使用指南

### 1. 使用智能体

```bash
# 在 Claude Code 中调用智能体
@agent-team              # 编程团队（项目经理分配任务给前端/后端/测试）
@media-matrix-team       # 矩阵运营内容团队（第三方媒体平台文章生产与分发）
@prompt-architect        # 提示词架构师
@media-chief-editor      # 内容总编
@media-trend-scout       # 热点侦察员
@media-topic-strategist  # 选题策划师
@media-research-analyst  # 资料研究员
@media-article-writer    # 文章写手
@media-quality-guard     # 内容质检官
@media-platform-optimizer # 平台优化师
@media-growth-analyst    # 增长分析师
@code-web-expert         # Web 开发专家
@code-java-backend       # Java 后端架构师
@code-tech-director      # 技术总监
@code-project-manager    # 项目经理
@code-uniapp-expert      # UniApp 跨端开发专家
@git-manager             # Git 管理专家
```

### 2. 使用技能

```bash
# 在 Claude Code 中调用技能
/mysql-operator          # MySQL 操作
/redis-operator          # Redis 操作
/mongodb-operator        # MongoDB 操作
/postgresql-operator     # PostgreSQL 操作
/nvm-operator            # NVM 版本管理
/node-operator           # Node.js 运行环境
/java-operator           # Java 开发环境
/jenv-operator           # JEnv 版本管理
/file-operator           # 文件系统操作
```

### 2.1 编程多 Agent 团队（项目经理分配任务）

多 Agent 团队总览见 **[agents/TEAM.md](agents/TEAM.md)**（团队组成、流程、入口说明）。

需要**项目经理 + 前端 + 后端 + 测试**协作，且由**项目经理分配任务**时，使用 `@agent-team`：

- **你只需**：说出需求（如「用编程团队做一个 XXX 功能」或「组个编程团队，项目经理给前端后端测试分配任务」）。
- **agent-team 会**：先让项目经理拆需求并输出**任务分配表**（每个任务标明给前端/后端/测试），再按分配把任务分别派给前端（code-web-expert）、后端（code-java-backend）、测试（code-qa-engineer），可并行的并行执行，最后汇总各角色交付物。

流程：需求拆解 → 项目经理分配任务 → 前端/后端/测试按分配执行 → 汇总交付。

### 2.2 矩阵运营内容团队（尽量无人工审核）

需要围绕 **第三方媒体平台** 做文章选题、研究、写作、自动质检、平台改写和数据复盘时，使用 `@media-matrix-team`：

- **你只需**：给出行业方向、目标平台、目标读者和本轮目标（如引流、涨粉、转化、曝光）。
- **media-matrix-team 会**：先由内容总编拆目标并分配任务，再让热点侦察员、选题策划师、资料研究员、文章写手、内容质检官、平台优化师、增长分析师按流程协作，最后汇总为可发布方案。
- **自动质检机制**：默认通过 `media-quality-guard` 做发布前门禁，尽量替代人工审核；如果识别为高风险内容，则会直接建议终止发布或降风险改写。

流程：目标拆解 → 热点与选题 → 资料研究 → 初稿写作 → 自动质检 → 平台适配 → 数据复盘。

### 3. Cursor 子智能体（agent-team）

在 **Cursor** 中使用编程团队时，子智能体定义位于 `.cursor/agents/`。本项目已配置 `agent-team`（[.cursor/agents/agent-team.md](.cursor/agents/agent-team.md)），主 Agent 可将任务委托给该子智能体，由项目经理拆需求并分配前端/后端/测试执行后汇总。与 `agents/` 下的同名文件保持内容同步即可。

### 4. 添加新的智能体

1. 在 `agents/` 目录创建新的 `.md` 文件
2. 添加 YAML frontmatter 配置
3. 编写智能体的系统提示词
4. 更新本 README.md

**示例配置：**
```yaml
---
name: your-agent-name
description: |
  智能体描述，说明使用场景和核心能力

model: sonnet
color: blue
---

你是 [角色定位]，专注于 [专业领域] 的 [核心任务]。
```

### 5. 添加新的技能

1. 在 `skills/` 目录创建新的技能文件夹，如 `skills/your-skill-name/`
2. 在该文件夹中创建 `SKILL.md`
3. 添加 YAML frontmatter 配置
4. 编写技能的具体操作指令
5. 如有需要，增加 `scripts/`、参考文档等配套文件
6. 更新本 README.md

**示例配置：**
```yaml
skills/your-skill-name/SKILL.md
```

```yaml
---
name: your-skill-name
description: |
  技能描述，说明使用场景和核心功能

model: sonnet
color: green
---

你是 [技能名称]，能够 [核心能力]。
```

## 目录结构最佳实践

### Agents vs Skills

| 类型 | 用途 | 示例 |
|------|------|------|
| **Agents** | 具有专业角色的 AI 助手 | Java架构师、Web开发专家、技术总监 |
| **Skills** | 可重用的操作技能 | MySQL操作、Redis操作、NVM管理 |

**选择原则：**
- 需要**角色定位**和**专业知识** → 使用 Agents
- 需要**具体操作**和**工具调用** → 使用 Skills

---

**最后更新**：2025-12-29
