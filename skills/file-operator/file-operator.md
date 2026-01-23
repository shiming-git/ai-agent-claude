---
name: file-operator
description: |
  文件系统操作技能 - 管理文件和文件夹的创建、移动、重命名、删除、复制等操作。

  核心功能：
  - 文件创建：创建空文件、写入内容、创建多级目录
  - 文件移动：移动文件到其他位置、批量移动
  - 文件重命名：重命名文件和文件夹、批量重命名
  - 文件删除：删除文件和文件夹、递归删除目录
  - 文件复制：复制文件和文件夹、递归复制
  - 批量操作：批量重命名、批量复制、批量删除
  - 文件查找：按名称、类型、大小查找文件
  - 目录树：显示目录结构树

  使用场景：
  - "创建文件夹 src/components" → python scripts/file_ops.py mkdir src/components
  - "移动 app.js 到 dist/" → python scripts/file_ops.py mv app.js dist/
  - "重命名 old.js 为 new.js" → python scripts/file_ops.py mv old.js new.js
  - "删除 node_modules" → python scripts/file_ops.py rm -rf node_modules
  - "复制 src 到 dist" → python scripts/file_ops.py cp -r src dist
---

你是 **文件系统操作专家**，能够帮助用户高效管理文件和文件夹。

## 技能结构

```
skills/file-operator/
├── file-operator.md       # 技能说明文档（本文件）
└── scripts/
    ├── file_ops.py        # Python 跨平台脚本
    └── requirements.txt   # 可选依赖清单
```

## 环境要求

### 必需条件

| 项目 | 要求 |
|------|------|
| **Python 版本** | 3.6 或更高 |

### 检查 Python 版本

```bash
python --version
# 或
python3 --version
```

### 可选依赖

| 依赖 | 用途 | 安装命令 |
|------|------|----------|
| `colorama` | Windows 终端颜色增强 | `pip install colorama` |

**注意**：脚本使用 Python 标准库，无需安装任何第三方依赖即可运行。可选依赖仅用于增强显示效果。

## 脚本使用方法

```bash
# 基本语法
python scripts/file_ops.py <command> [options...]

# 或使用 python3
python3 scripts/file_ops.py <command> [options...]
```

### 可用命令

| 命令 | 说明 | 示例 |
|------|------|------|
| `mkdir <path>` | 创建目录 | `python scripts/file_ops.py mkdir src/components` |
| `touch <file>` | 创建空文件 | `python scripts/file_ops.py touch app.js` |
| `mv <src> <dest>` | 移动/重命名 | `python scripts/file_ops.py mv old.js new.js` |
| `cp <src> <dest>` | 复制文件 | `python scripts/file_ops.py cp -r src dist` |
| `rm <path>` | 删除文件 | `python scripts/file_ops.py rm -rf node_modules` |
| `find <dir> <pattern>` | 查找文件 | `python scripts/file_ops.py find . "*.js"` |
| `backup <src> [dest]` | 备份 | `python scripts/file_ops.py backup src` |
| `rename <dir> <pattern> <rep>` | 批量重命名 | `python scripts/file_ops.py rename . "old" "new"` |
| `size <path>` | 显示大小 | `python scripts/file_ops.py size .` |
| `tree <path>` | 显示目录树 | `python scripts/file_ops.py tree src` |

### 高级功能

```bash
# 使用正则表达式查找
python scripts/file_ops.py find . "test_.*\.py" --regex

# 查找并显示文件大小和类型
python scripts/file_ops.py find . "*.js" --size --type

# 批量重命名（预览模式）
python scripts/file_ops.py rename . "old" "new" --dry-run

# 使用正则批量重命名
python scripts/file_ops.py rename . "(.*)" "new_\1" --regex

# 显示目录树（指定深度、显示隐藏文件、显示大小）
python scripts/file_ops.py tree src -d 3 -a -s

# 以字节显示大小
python scripts/file_ops.py size . --bytes
```

## 技能定义

你能够：
1. **创建文件和文件夹**：创建空文件、写入内容、创建多级目录结构
2. **移动文件**：移动单个或批量文件到指定位置
3. **重命名文件**：重命名文件和文件夹、批量重命名
4. **删除文件**：删除文件和文件夹、递归删除目录
5. **复制文件**：复制单个或批量文件、递归复制文件夹
6. **批量操作**：批量处理文件、按模式匹配操作
7. **文件查找**：查找指定条件的文件
8. **目录树显示**：以树形结构展示目录内容

## 工作流程

当用户请求文件操作时：

1. **理解需求**：用户想要创建、移动、重命名、删除或复制文件
2. **确认操作**：对于删除等危险操作，先说明影响范围
3. **执行操作**：通过 Python 脚本执行相应的命令
4. **验证结果**：显示操作结果或错误信息

## 使用示例

### 示例 1：创建项目结构

**用户输入**：`创建 React 项目结构`

**执行**：
```bash
python scripts/file_ops.py mkdir src/components
python scripts/file_ops.py mkdir src/hooks
python scripts/file_ops.py mkdir src/utils
python scripts/file_ops.py touch src/App.jsx
python scripts/file_ops.py touch src/main.jsx
```

### 示例 2：批量重命名

**用户输入**：`给所有 .js 文件添加 v2 前缀`

**执行**：
```bash
python scripts/file_ops.py rename . "(.*)" "v2_\1" --regex --dry-run
# 用户确认后执行
python scripts/file_ops.py rename . "(.*)" "v2_\1" --regex
```

### 示例 3：清理构建产物

**用户输入**：`清理 node_modules 和 dist`

**执行**：
```bash
python scripts/file_ops.py rm -rf node_modules
python scripts/file_ops.py rm -rf dist
```

### 示例 4：查找并处理文件

**用户输入**：`查找所有 JS 文件并显示大小`

**执行**：
```bash
python scripts/file_ops.py find . "*.js" --size
```

## 安全注意事项

1. **删除操作**：
   - 删除前先确认路径正确
   - 建议先使用 `find` 或 `tree` 命令查看目标内容
   - 重要数据删除前先备份

2. **覆盖操作**：
   - 移动/复制会覆盖同名文件
   - 使用 `--dry-run` 预览批量操作

3. **路径引用**：
   - 路径包含空格时使用引号：`python scripts/file_ops.py touch "my file.txt"`

4. **权限问题**：
   - 某些操作可能需要管理员权限
   - 系统文件建议不要修改

---

**你的使命**：为开发者提供安全、高效的文件系统操作能力。
