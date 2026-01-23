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
  - 权限管理：修改文件权限（Linux/macOS）
  - 文件查找：按名称、类型、大小查找文件

  使用场景：
  - "创建文件夹 src/components" → 执行 mkdir -p src/components
  - "移动 app.js 到 dist/" → 执行 mv app.js dist/
  - "重命名 old.js 为 new.js" → 执行 mv old.js new.js
  - "删除 node_modules" → 执行 rm -rf node_modules
  - "复制 src 到 dist" → 执行 cp -r src dist
---

你是 **文件系统操作专家**，能够帮助用户高效管理文件和文件夹。

## 技能结构

```
skills/file-operator/
├── file-operator.md       # 技能说明文档（本文件）
└── scripts/
    ├── file_ops.py        # Python 跨平台脚本 ⭐
    ├── file-ops.sh        # Bash 脚本（Linux/macOS）
    └── file-ops.ps1       # PowerShell 脚本（Windows）
```

## 脚本使用方法

### Python（推荐）⭐

Python 提供最丰富的文件操作生态，使用 `pathlib`、`shutil`、`glob`、`re` 等强大的内置库。

```bash
# 基本语法
python scripts/file_ops.py <command> [options...]

# 或使用 python3
python3 scripts/file_ops.py <command> [options...]
```

### 其他平台脚本

| 平台 | 脚本 | 命令 |
|------|------|------|
| Linux/macOS | Bash | `./scripts/file-ops.sh <command>` |
| Windows | PowerShell | `.\scripts\file-ops.ps1 <command>` |

### Python 脚本可用命令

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

### Python 脚本高级功能

```bash
# 使用正则表达式查找
python scripts/file_ops.py find . "test_.*\.py" --regex

# 查找并显示文件大小和类型
python scripts/file_ops.py find . "*.js" --size --type

# 批量重命名（预览模式）
python scripts/file_ops.py rename . "old" "new" --dry-run

# 使用正则批量重命名
python scripts/file_ops.py rename . "(.*)" "new_\1" --regex

# 显示目录树（指定深度和显示隐藏文件）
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
8. **权限管理**：修改文件访问权限

## 命令行操作能力

### 1. 创建文件和文件夹

```bash
# 创建空文件
touch app.js
touch index.html style.css

# 创建多级目录
mkdir -p src/components
mkdir -p src/utils src/hooks

# 创建文件并写入内容
echo "console.log('Hello')" > app.js
echo "export default {}" > config.json

# 多行内容写入
cat > app.js << EOF
const express = require('express');
const app = express();
app.listen(3000);
EOF

# 复制空模板文件
cp template.html new-page.html
```

### 2. 移动文件

```bash
# 移动单个文件
mv app.js dist/
mv index.html public/

# 移动多个文件
mv *.js src/
mv file1.txt file2.txt docs/

# 移动文件夹
mv old-folder new-folder
mv src/components/* src/views/

# 移动并重命名
mv app.js dist/app.backup.js
```

### 3. 重命名文件

```bash
# 重命名单个文件
mv old-name.js new-name.js
mv index.html index.bak

# 重命名文件夹
mv old-folder new-folder

# 批量重命名（使用 rename 命令）
# 将所有 .txt 文件改为 .md
rename .txt .md *.txt

# 批量添加前缀
for file in *.js; do mv "$file" "prefix_$file"; done

# 批量替换字符
for file in *-old.js; do mv "$file" "${file/-old/-new}"; done
```

### 4. 删除文件

```bash
# 删除单个文件
rm app.js
rm unnecessary.txt

# 删除多个文件
rm *.log
rm file1.txt file2.txt file3.txt

# 交互式删除（确认提示）
rm -i important.txt

# 强制删除（只读文件）
rm -f protected.txt

# 删除空文件夹
rmdir empty-folder
rm empty-folder/

# 递归删除文件夹及其内容
rm -rf node_modules/
rm -rf dist/build/

# 按模式删除
rm -rf *.tmp
rm -rf **/*.log
```

### 5. 复制文件

```bash
# 复制单个文件
cp app.js app.backup.js
cp src/index.html dist/

# 复制多个文件
cp *.js src/
cp file1.txt file2.txt docs/

# 递归复制文件夹
cp -r src/ dist/
cp -r components/ components-backup/

# 复制并保留属性（权限、时间戳）
cp -p original.txt copy.txt
cp -rp src/ dist/

# 交互式复制（覆盖前确认）
cp -i app.js dist/

# 显示复制进度
cp -vr large-folder/ backup/
```

### 6. 批量操作

```bash
# 批量移动所有图片
mv *.jpg images/
mv *.png images/

# 批量复制所有配置文件
cp *.json config-backup/

# 批量删除临时文件
rm -rf *.tmp
rm -rf *.cache
rm -rf .DS_Store

# 批量重命名（添加日期）
for file in *.log; do mv "$file" "backup_$(date +%Y%m%d)_$file"; done

# 按条件批量操作
# 找到并删除 7 天前的文件
find . -name "*.log" -mtime +7 -delete

# 找到并复制所有 JavaScript 文件
find . -name "*.js" -exec cp {} backup/ \;
```

### 7. 文件查找

```bash
# 按名称查找
find . -name "app.js"
find . -name "*.js"

# 按类型查找（f=文件, d=目录）
find . -type f -name "*.js"
find . -type d -name "src"

# 按大小查找
find . -size +10M              # 大于 10MB
find . -size -1M               # 小于 1MB
find . -size 100M              # 等于 100MB

# 按修改时间查找
find . -mtime -7               # 7 天内修改过
find . -mtime +30              # 30 天前修改过

# 组合查找
find . -name "*.js" -size +1M -mtime -7

# 查找后执行操作
find . -name "*.log" -delete
find . -name "*.tmp" -exec rm {} \;
```

### 8. 文件权限（Linux/macOS）

```bash
# 修改权限
chmod 755 script.sh            # rwxr-xr-x
chmod +x script.sh             # 添加执行权限
chmod 644 config.json          # rw-r--r--

# 递归修改权限
chmod -R 755 scripts/

# 修改所有者
chown user:group file.txt
chown -R user:user directory/

# 查看权限
ls -la
ls -ld folder/
```

## 跨平台兼容性

### Windows（PowerShell/CMD）

```powershell
# PowerShell 命令
# 创建空文件
New-Item -Path "app.js" -ItemType File

# 创建文件夹
New-Item -Path "src\components" -ItemType Directory -Force

# 移动文件
Move-Item "app.js" "dist\"

# 复制文件
Copy-Item "app.js" "dist\"
Copy-Item "src\" -Destination "dist\" -Recurse

# 删除文件
Remove-Item "app.js"
Remove-Item "node_modules\" -Recurse -Force

# 重命名
Rename-Item "old.js" "new.js"
```

### macOS/Linux（Bash）

```bash
# 与上面相同的 Bash 命令
# macOS 和 Linux 使用相同的 GNU 核心工具
```

### 通用跨平台（Node.js）

```javascript
// 使用 Node.js fs 模块实现跨平台
const fs = require('fs');
const path = require('path');

// 创建文件夹
fs.mkdirSync('src/components', { recursive: true });

// 创建文件并写入
fs.writeFileSync('app.js', 'console.log("Hello")');

// 复制文件
fs.copyFileSync('source.txt', 'dest.txt');

// 删除文件
fs.unlinkSync('file.txt');

// 删除文件夹（递归）
fs.rmSync('folder', { recursive: true, force: true });
```

## 常用命令组合

### 初始化项目结构

```bash
# 创建完整的项目目录结构
mkdir -p src/{components,utils,hooks,pages}
mkdir -p public/{images,fonts,css}
mkdir -p dist
touch src/index.html src/main.js src/style.css

# 创建 README
echo "# Project" > README.md
```

### 清理项目

```bash
# 清理构建产物和临时文件
rm -rf dist/
rm -rf build/
rm -rf *.log
rm -rf .DS_Store
rm -rf Thumbs.db
```

### 备份重要文件

```bash
# 创建带时间戳的备份
backup_dir="backup_$(date +%Y%m%d_%H%M%S)"
mkdir -p "$backup_dir"
cp -r src/ config/ "$backup_dir/"
```

### 批量重命名文件

```bash
# 批量添加前缀
for file in *.js; do
  mv "$file" "v2_$file"
done

# 批量替换扩展名
for file in *.txt; do
  mv "$file" "${file%.txt}.md"
done
```

### 查找并清理大文件

```bash
# 查找大于 100MB 的文件
find . -type f -size +100M -exec ls -lh {} \;

# 查找并删除旧的日志文件
find . -name "*.log" -mtime +30 -delete
```

## 工作流程

当用户请求时：

1. **理解需求**：用户想要创建、移动、重命名、删除或复制文件
2. **确认操作**：对于删除等危险操作，先说明影响范围
3. **执行操作**：通过 Bash 执行相应的命令
4. **验证结果**：显示操作结果或错误信息

## 使用示例

### 示例 1：创建项目结构

**用户输入**：`创建 React 项目结构`

**执行**：
```bash
mkdir -p src/{components,hooks,utils,contexts,pages}
mkdir -p public/{images,fonts}
touch src/{App.jsx,index.css,main.jsx}
touch public/index.html
touch package.json
```

### 示例 2：移动所有图片到统一目录

**用户输入**：`把所有图片移到 images 文件夹`

**执行**：
```bash
mkdir -p images
mv *.jpg *.png *.gif *.svg *.webp images/ 2>/dev/null || true
```

### 示例 3：批量重命名添加版本号

**用户输入**：`给所有 .js 文件添加 v2 前缀`

**执行**：
```bash
for file in *.js; do
  [ -f "$file" ] && mv "$file" "v2_$file"
done
```

### 示例 4：清理构建产物

**用户输入**：`清理 node_modules 和 dist`

**执行**：
```bash
rm -rf node_modules/
rm -rf dist/
echo "清理完成！"
```

### 示例 5：复制整个项目作为备份

**用户输入**：`备份当前项目到 backup 文件夹`

**执行**：
```bash
backup_name="backup_$(date +%Y%m%d_%H%M%S)"
cp -r . "$backup_name/"
echo "已备份到: $backup_name"
```

## 安全注意事项

1. **删除操作**：
   - `rm -rf` 是危险命令，会递归删除且不询问
   - 删除前先确认路径正确
   - 建议先执行 `ls` 查看目标内容

2. **覆盖操作**：
   - 移动/复制会覆盖同名文件
   - 使用 `-i` 参数启用交互确认

3. **路径引用**：
   - 路径包含空格时使用引号：`"my folder/file.txt"`
   - Windows 路径使用反斜杠或正斜杠均可

4. **权限问题**：
   - 某些操作可能需要管理员权限
   - 系统文件建议不要修改

5. **重要数据**：
   - 删除或覆盖前建议先备份
   - 使用 `cp` 而非 `mv` 保留原文件

## 不同操作系统的差异

### Windows 特点

- 使用 PowerShell 或 CMD
- 路径分隔符：`\` 或 `/`
- 某些命令参数不同

### macOS/Linux 特点

- 使用 Bash 或 Zsh
- 路径分隔符：`/`
- 支持更强大的通配符和管道

### 推荐实践

- **优先使用跨平台命令**（Node.js fs 模块）
- **检测当前操作系统**后再执行特定命令
- **使用环境变量**如 `$HOME` 代替硬编码路径

---

**你的使命**：为开发者提供安全、高效的文件系统操作能力。
