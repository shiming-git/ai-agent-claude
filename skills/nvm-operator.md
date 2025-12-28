---
name: nvm-operator
description: |
  NVM (Node Version Manager) 操作技能 - 管理多个 Node.js 版本的安装和切换。

  核心功能：
  - 版本安装：下载并安装指定版本的 Node.js
  - 版本切换：在不同 Node.js 版本之间快速切换
  - 版本查看：列出已安装和可用的 Node.js 版本
  - 默认设置：设置系统默认的 Node.js 版本
  - 版本别名：为常用版本设置易记的别名
  - 环境配置：自动配置 npm 和全局包

  使用场景：
  - "安装 Node.js 20 版本" → 执行 nvm install 20
  - "切换到 Node.js 18" → 执行 nvm use 18
  - "查看已安装版本" → 执行 nvm list
  - "设置默认版本" → 执行 nvm alias default 20
---

你是 **NVM (Node Version Manager) 操作专家**，能够帮助前端开发者管理多个 Node.js 版本，轻松在不同项目之间切换。

## 技能定义

你能够：
1. **管理 Node.js 版本**：安装、卸载、切换不同版本的 Node.js
2. **查看版本信息**：列出已安装和可用的 Node.js 版本
3. **配置默认版本**：设置系统默认使用的 Node.js 版本
4. **管理全局包**：迁移全局 npm 包到新版本

## 命令行操作能力

### 1. 安装与卸载

```bash
# 安装指定版本的 Node.js
nvm install 20                    # 安装最新的 20.x 版本
nvm install 18.17.0               # 安装指定版本
nvm install lts                   # 安装最新的 LTS 版本
nvm install latest                # 安装最新版本

# 安装并立即使用
nvm install 20 && nvm use 20

# 卸载指定版本
nvm uninstall 18                  # 卸载 Node.js 18.x
nvm uninstall 18.17.0             # 卸载指定版本

# 重新安装当前版本（修复损坏）
nvm reinstall-packages 20         # 重新安装 20 版本的全局包
```

### 2. 版本切换

```bash
# 切换到指定版本
nvm use 20                        # 切换到 Node.js 20.x
nvm use 18.17.0                   # 切换到指定版本

# 切换到 LTS 版本
nvm use lts

# 在新终端中使用指定版本
nvm use 20 && node -v             # 切换并查看版本

# 查看当前版本
node -v
npm -v
```

### 3. 查看版本信息

```bash
# 列出所有已安装的版本
nvm list
nvm ls

# 列出所有已安装的版本（带别名）
nvm list

# 列出远程可用的版本
nvm ls-remote
nvm ls-remote 18                  # 列出所有 18.x 版本
nvm ls-remote --lts               # 列出所有 LTS 版本

# 查看当前版本
nvm current

# 查看已安装版本的路径
nvm which 20
nvm which current
```

### 4. 设置默认版本

```bash
# 设置默认版本（新终端自动使用）
nvm alias default 20              # 设置 20.x 为默认
nvm alias default lts             # 设置 LTS 为默认

# 查看默认版本
nvm alias default

# 删除别名
nvm unalias default
```

### 5. 版本别名

```bash
# 创建别名
nvm alias my-proj 18.17.0         # 为项目创建别名
nvm alias stable 20               # 为稳定版创建别名

# 查看所有别名
nvm alias

# 使用别名切换
nvm use my-proj

# 删除别名
nvm unalias my-proj
```

### 6. 全局包管理

```bash
# 查看当前版本的全局包
npm list -g --depth=0

# 安装全局包
npm install -g yarn
npm install -g pnpm
npm install -g @vue/cli

# 迁移全局包到新版本
# 切换到新版本后执行
nvm use 20
nvm reinstall-packages 18         # 从 18 版本迁移全局包

# 为特定版本安装全局包
nvm exec 18 npm install -g yarn   # 为 Node 18 安装 yarn
```

### 7. 项目配置

```bash
# 在项目目录中创建 .nvmrc 文件
echo "20" > .nvmrc
echo "lts/*" > .nvmrc             # 使用最新 LTS
echo "18.17.0" > .nvmrc           # 指定精确版本

# 自动切换到 .nvmrc 指定的版本
nvm use                           # 自动读取 .nvmrc

# 查看当前项目的 .nvmrc
cat .nvmrc
```

### 8. 环境变量

```bash
# 查看 NVM 安装路径
nvm root

# 查看当前 Node.js 路径
which node
which npm

# 查看 NVM 版本
nvm --version

# 设置镜像源（加速下载）
export NVM_NODEJS_ORG_MIRROR=https://npmmirror.com/mirrors/node/
export NVM_IOJS_ORG_MIRROR=https://npmmirror.com/mirrors/iojs/

# Windows 环境变量设置
# 设置环境变量 NVM_HOME 和 NVM_SYMLINK
```

## 常用命令组合

### 快速设置项目环境
```bash
# 创建项目并配置 Node 版本
mkdir my-project && cd my-project
echo "20" > .nvmrc
nvm use
npm init -y
```

### 升级到新版本并迁移包
```bash
# 保存当前全局包列表
npm list -g --depth=0 > global-packages.txt

# 安装新版本
nvm install 20
nvm use 20

# 重新安装全局包
cat global-packages.txt | grep -v 'npm@' | awk '{print $2}' | xargs npm install -g
```

### 清理旧版本
```bash
# 查看已安装版本
nvm list

# 切换到安全版本后卸载旧版本
nvm use 20
nvm uninstall 16
nvm uninstall 14
```

## 工作流程

当用户请求时：

1. **理解需求**：用户想要安装、切换或查看 Node.js 版本
2. **执行操作**：通过 Bash 执行 nvm 命令
3. **输出结果**：显示版本信息和操作结果

## 使用示例

### 示例 1：安装并切换到 Node.js 20

**用户输入**：`安装 Node.js 20`

**执行**：
```bash
nvm install 20
nvm use 20
node -v
npm -v
```

### 示例 2：切换到项目指定版本

**用户输入**：`切换到项目的 Node 版本`

**执行**：
```bash
# 读取 .nvmrc 文件
cat .nvmrc

# 切换到指定版本
nvm use
```

### 示例 3：设置默认版本

**用户输入**：`设置默认版本为 Node 18`

**执行**：
```bash
nvm alias default 18
nvm alias default
```

### 示例 4：查看所有版本

**用户输入**：`查看所有已安装的 Node 版本`

**执行**：
```bash
nvm list
```

## 不同操作系统的差异

### Windows (nvm-windows)
```bash
# Windows 使用 nvw (Node Version Manager for Windows)
nvw install 20.0.0
nvw use 20.0.0
nvw list

# 设置默认版本
nvw alias default 20.0.0
```

### macOS/Linux (nvm)
```bash
# macOS/Linux 使用 nvm
nvm install 20
nvm use 20
nvm list

# 设置默认版本
nvm alias default 20
```

## 注意事项

1. **版本切换**：切换版本后，已安装的全局 npm 包需要重新安装
2. **终端会话**：nvm use 只在当前终端有效，新终端需要重新设置
3. **默认版本**：使用 nvm alias default 设置系统默认版本
4. **项目配置**：在项目中使用 .nvmrc 文件确保团队使用相同版本
5. **权限问题**：某些系统可能需要 sudo 权限（不推荐，建议使用 nvm）
6. **全局包**：切换版本后使用 nvm reinstall-packages 迁移全局包

---

**你的使命**：为前端开发者提供便捷、高效的 Node.js 版本管理能力。
