# AI 智能体管理仓库

> 用于管理 Claude Code 的 AI 智能体知识文档，包括 agents、rules、skills 等资源的统一管理平台。

## 项目简介

本项目是一个专门为 Claude Code 设计的 AI 智能体资源管理系统，提供结构化的方式来组织和管理智能体配置、规则定义和技能模块。通过统一的目录结构和规范的文件组织，帮助开发者更好地维护和复用 AI 智能体相关资源。

## 项目结构

```
ai-agent-claude/
├── agents/          # AI 智能体配置文件
│   ├── profiles/    # 智能体角色定义
│   ├── templates/   # 智能体模板
│   └── examples/    # 示例智能体
├── rules/           # 规则和约束定义
│   ├── prompts/     # 提示词规则
│   ├── constraints/ # 约束条件
│   └── guidelines/  # 指导原则
├── skills/          # 技能模块定义
│   ├── core/        # 核心技能
│   ├── custom/      # 自定义技能
│   └── plugins/     # 插件技能
└── README.md        # 项目说明文档
```

## 核心模块说明

### 📁 Agents（智能体）

存放 AI 智能体的配置文件和角色定义，每个智能体可以包含：
- 角色定位和职责描述
- 行为模式和响应规则
- 能力边界和限制条件
- 专用工具和资源引用

**用途示例**：
- 代码审查专家
- 文档编写助手
- 测试用例生成器
- 架构设计顾问

### 📁 Rules（规则）

定义智能体在执行任务时需要遵循的规则和约束，包括：
- 提示词工程规则
- 输出格式规范
- 安全约束条件
- 最佳实践指南

**用途示例**：
- 代码风格规范
- 响应长度限制
- 敏感信息过滤规则
- 多语言支持规则

### 📁 Skills（技能）

封装可复用的能力模块，供智能体调用和组合，包括：
- 文本处理技能
- 代码分析技能
- 数据转换技能
- 集成接口技能

**用途示例**：
- 代码格式化
- 文档解析
- API 调用封装
- 文件操作工具

## 在 Claude Code 中使用

### 1. 智能体配置引用

在 Claude Code 的对话中，可以通过引用配置文件来加载智能体定义：

```markdown
请参考 [agents/profiles/code-reviewer.md](agents/profiles/code-reviewer.md) 执行代码审查
```

### 2. 规则应用

将规则文件应用于当前对话：

```markdown
按照 [rules/prompts/style-guide.md](rules/prompts/style-guide.md) 中的规范重构代码
```

### 3. 技能调用

使用预定义的技能模块：

```markdown
使用 [skills/core/formatter.md](skills/core/formatter.md) 中的格式化技能处理这段代码
```

### 4. 全局配置集成

将项目路径添加到 Claude Code 的全局配置中：

在用户的全局 `CLAUDE.md` 文件中添加：

```markdown
## AI 智能体资源库

智能体配置路径：`e:\Ai_tool\ai-agent-claude\agents\`
规则文件路径：`e:\Ai_tool\ai-agent-claude\rules\`
技能模块路径：`e:\Ai_tool\ai-agent-claude\skills\`
```

## 最佳实践

### 文件命名规范

- 使用小写字母和连字符：`code-reviewer.md`
- 语义化命名：清晰表达文件用途
- 统一后缀名：配置文件统一使用 `.md` 或 `.yaml`

### 内容组织建议

1. **模块化设计**：每个智能体/规则/技能独立成文件
2. **版本控制**：使用 Git 管理所有变更历史
3. **文档完善**：为每个模块添加清晰的说明注释
4. **示例丰富**：提供充足的示例文件供参考

### 协作流程

1. **需求确认**：明确智能体的功能定位
2. **配置编写**：创建或修改相应的配置文件
3. **测试验证**：在 Claude Code 中测试效果
4. **迭代优化**：根据使用反馈持续改进
5. **版本提交**：将成熟的配置提交到仓库

## 开发路线图

- [ ] 添加智能体配置示例
- [ ] 定义规则文件模板
- [ ] 开发核心技能模块
- [ ] 建立配置验证机制
- [ ] 编写详细的开发文档
- [ ] 集成自动化测试

## 贡献指南

欢迎提交 Issue 和 Pull Request 来完善这个项目！

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 许可证

本项目采用 MIT 许可证。详见 LICENSE 文件。

## 联系方式

如有问题或建议，欢迎通过 Issue 进行交流。

---

**最后更新**：2025-12-27
