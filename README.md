# AI 智能体管理仓库

> 用于管理 Claude Code 的 AI 智能体配置文件。

## 项目简介

本项目是一个专门为 Claude Code 设计的 AI 智能体资源管理系统，提供结构化的方式来组织和管理智能体配置。通过统一的目录结构和规范的文件组织，帮助开发者更好地维护和复用 AI 智能体相关资源。

## 项目结构

```
ai-agent-claude/
├── agents/          # AI 智能体配置文件
├── skills/          # 技能模块定义
└── README.md        # 项目说明文档
```

## 已配置的智能体

### 📁 Agents（智能体）

| 智能体 | 描述 |
|--------|------|
| [prompt-architect](agents/profiles/prompt-architect.md) | 领域驱动提示词架构师 - 基于行业知识和规范标准的专业智能体设计师 |
| [code-web-expert](agents/code-web-expert.md) | 全栈Web工程师 - 精通Vue/React双技术栈，擅长UI交互设计与Canvas图形渲染 |
| [code-java-backend](agents/code-java-backend.md) | Java后端架构师 - 专注于企业级Java应用架构设计、微服务和单体架构开发 |
| [code-tech-director](agents/code-tech-director.md) | 技术总监 - 专注于技术战略规划、系统架构设计、技术选型和技术标准制定 |
| [code-project-manager](agents/code-project-manager.md) | 项目经理 - 专注于需求分析、需求拆解、任务分配和项目进度管理 |

## 已配置的技能模块

### 🛠️ Skills（技能）

| 技能 | 描述 |
|------|------|
| [mysql-operator](skills/mysql-operator.md) | MySQL数据库操作 - 建表SQL生成、查询性能分析、索引优化、数据迁移 |
| [redis-operator](skills/redis-operator.md) | Redis缓存操作 - 缓存Key设计、缓存读写代码、穿透/击穿/雪崩解决方案、分布式锁 |

---

**最后更新**：2025-12-28
