#Requires -Version 5.1

<################################################################################
# 文件系统操作脚本 - PowerShell 版本
#
# 使用方法:
#   .\file-ops.ps1 <command> [options...]
#
# 命令列表:
#   mkdir <path>          创建目录（支持多级）
#   touch <file>          创建空文件
#   mv <src> <dest>       移动/重命名文件
#   cp <src> <dest>       复制文件
#   rm <path>             删除文件或目录
#   find <dir> <pattern>  查找文件
#   backup <src> [dest]   备份文件或目录
################################################################################>

# 颜色输出函数
function Write-Success {
    param([string]$Message)
    Write-Host "✓ $Message" -ForegroundColor Green
}

function Write-Error {
    param([string]$Message)
    Write-Host "✗ $Message" -ForegroundColor Red
    exit 1
}

function Write-Info {
    param([string]$Message)
    Write-Host "ℹ $Message" -ForegroundColor Blue
}

function Write-Warn {
    param([string]$Message)
    Write-Host "⚠ $Message" -ForegroundColor Yellow
}

# ==================== 命令实现 ====================

# 创建目录（支持多级）
function Invoke-Mkdir {
    param([string]$DirPath)

    if ([string]::IsNullOrEmpty($DirPath)) {
        Write-Error "请指定目录路径"
    }

    if (Test-Path $DirPath) {
        Write-Warn "目录已存在: $DirPath"
        return
    }

    New-Item -Path $DirPath -ItemType Directory -Force | Out-Null
    Write-Success "创建目录: $DirPath"
}

# 创建空文件
function Invoke-Touch {
    param([string]$FilePath)

    if ([string]::IsNullOrEmpty($FilePath)) {
        Write-Error "请指定文件路径"
    }

    $dir = Split-Path $FilePath -Parent

    if (-not [string]::IsNullOrEmpty($dir) -and -not (Test-Path $dir)) {
        New-Item -Path $dir -ItemType Directory -Force | Out-Null
    }

    if (Test-Path $FilePath) {
        # 更新时间戳
        (Get-Item $FilePath).LastWriteTime = Get-Date
    } else {
        New-Item -Path $FilePath -ItemType File | Out-Null
    }

    Write-Success "创建文件: $FilePath"
}

# 移动/重命名文件
function Invoke-Move {
    param([string]$Source, [string]$Destination)

    if ([string]::IsNullOrEmpty($Source) -or [string]::IsNullOrEmpty($Destination)) {
        Write-Error "请指定源路径和目标路径"
    }

    if (-not (Test-Path $Source)) {
        Write-Error "源文件不存在: $Source"
    }

    Move-Item -Path $Source -Destination $Destination -Force
    Write-Success "移动: $Source → $Destination"
}

# 复制文件
function Invoke-Copy {
    param([string]$Source, [string]$Destination, [switch]$Recursive)

    if ([string]::IsNullOrEmpty($Source) -or [string]::IsNullOrEmpty($Destination)) {
        Write-Error "请指定源路径和目标路径"
    }

    if (-not (Test-Path $Source)) {
        Write-Error "源文件不存在: $Source"
    }

    $item = Get-Item $Source

    if ($item.PSIsContainer -and -not $Recursive) {
        Write-Error "源是目录，请使用 -Recursive 选项递归复制"
    }

    if ($Recursive) {
        Copy-Item -Path $Source -Destination $Destination -Recurse -Force
    } else {
        Copy-Item -Path $Source -Destination $Destination -Force
    }

    Write-Success "复制: $Source → $Destination"
}

# 删除文件或目录
function Invoke-Remove {
    param([string]$Path, [switch]$Recursive, [switch]$Force)

    if ([string]::IsNullOrEmpty($Path)) {
        Write-Error "请指定要删除的路径"
    }

    if (-not (Test-Path $Path)) {
        if ($Force) {
            Write-Info "文件不存在，跳过: $Path"
            return
        }
        Write-Error "文件不存在: $Path"
    }

    $item = Get-Item $Path

    if ($item.PSIsContainer -and -not $Recursive) {
        Write-Error "目标是目录，请使用 -Recursive 选项递归删除"
    }

    Remove-Item -Path $Path -Recurse:$Recursive -Force:$Force
    Write-Success "删除: $Path"
}

# 查找文件
function Invoke-Find {
    param([string]$Directory, [string]$Pattern)

    if ([string]::IsNullOrEmpty($Directory) -or [string]::IsNullOrEmpty($Pattern)) {
        Write-Error "请指定目录和搜索模式"
    }

    if (-not (Test-Path $Directory)) {
        Write-Error "目录不存在: $Directory"
    }

    $results = Get-ChildItem -Path $Directory -Recurse -File -Filter $Pattern -ErrorAction SilentlyContinue

    if (-not $results) {
        Write-Info "未找到匹配的文件"
        return
    }

    Write-Host ""
    Write-Host "找到以下文件:" -ForegroundColor Blue
    $results | ForEach-Object {
        Write-Host "  " -NoNewline
        Write-Host $_.FullName -ForegroundColor Gray
    }
    Write-Host ""
    Write-Host "共找到 $($results.Count) 个文件" -ForegroundColor Cyan
    Write-Host ""
}

# 备份文件或目录
function Invoke-Backup {
    param([string]$Source, [string]$Destination)

    if ([string]::IsNullOrEmpty($Source)) {
        Write-Error "请指定要备份的路径"
    }

    if (-not (Test-Path $Source)) {
        Write-Error "源路径不存在: $Source"
    }

    if ([string]::IsNullOrEmpty($Destination)) {
        $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
        $Destination = "backup_$timestamp"
    }

    $sourceName = Split-Path $Source -Leaf
    $backupPath = Join-Path $Destination $sourceName

    if (-not (Test-Path $Destination)) {
        New-Item -Path $Destination -ItemType Directory | Out-Null
    }

    $item = Get-Item $Source

    if ($item.PSIsContainer) {
        Copy-Item -Path $Source -Destination $backupPath -Recurse -Force
    } else {
        Copy-Item -Path $Source -Destination $backupPath -Force
    }

    Write-Success "备份完成: $backupPath"
}

# 显示帮助信息
function Show-Help {
    Write-Host ""
    Write-Host "文件系统操作脚本" -ForegroundColor Blue
    Write-Host ""
    Write-Host "用法:" -ForegroundColor Yellow
    Write-Host "  .\file-ops.ps1 <command> [options...]"
    Write-Host ""
    Write-Host "命令:" -ForegroundColor Yellow
    Write-Host "  mkdir <path>          " -NoNewline -ForegroundColor Green
    Write-Host "创建目录（支持多级）"
    Write-Host "  touch <file>          " -NoNewline -ForegroundColor Green
    Write-Host "创建空文件"
    Write-Host "  mv <src> <dest>       " -NoNewline -ForegroundColor Green
    Write-Host "移动/重命名文件"
    Write-Host "  cp <src> <dest>       " -NoNewline -ForegroundColor Green
    Write-Host "复制文件"
    Write-Host "  cp -r <src> <dest>    " -NoNewline -ForegroundColor Green
    Write-Host "递归复制目录"
    Write-Host "  rm <path>             " -NoNewline -ForegroundColor Green
    Write-Host "删除文件"
    Write-Host "  rm -r <path>          " -NoNewline -ForegroundColor Green
    Write-Host "递归删除目录"
    Write-Host "  rm -f <path>          " -NoNewline -ForegroundColor Green
    Write-Host "强制删除（忽略不存在）"
    Write-Host "  find <dir> <pattern>  " -NoNewline -ForegroundColor Green
    Write-Host "查找文件（支持通配符）"
    Write-Host "  backup <src> [dest]   " -NoNewline -ForegroundColor Green
    Write-Host "备份文件或目录"
    Write-Host ""
    Write-Host "示例:" -ForegroundColor Yellow
    Write-Host "  .\file-ops.ps1 mkdir src\components"
    Write-Host "  .\file-ops.ps1 touch app.js"
    Write-Host "  .\file-ops.ps1 mv old.js new.js"
    Write-Host "  .\file-ops.ps1 cp -r src dist"
    Write-Host "  .\file-ops.ps1 rm -r node_modules"
    Write-Host "  .\file-ops.ps1 find . *.js"
    Write-Host "  .\file-ops.ps1 backup src"
    Write-Host ""
    Write-Host "选项:" -ForegroundColor Yellow
    Write-Host "  -h, --help             " -NoNewline -ForegroundColor Green
    Write-Host "显示帮助信息"
    Write-Host "  -v, --version          " -NoNewline -ForegroundColor Green
    Write-Host "显示版本信息"
    Write-Host ""
}

# 显示版本信息
function Show-Version {
    Write-Host "file-ops v1.0.0"
}

# ==================== 主程序 ====================

function Main {
    if ($args.Count -eq 0) {
        Show-Help
        return
    }

    $command = $args[0]

    switch ($command) {
        "-h" { Show-Help; return }
        "--help" { Show-Help; return }
        "-v" { Show-Version; return }
        "--version" { Show-Version; return }

        "mkdir" {
            if ($args.Count -lt 2) { Write-Error "请指定目录路径" }
            Invoke-Mkdir -DirPath $args[1]
        }

        "touch" {
            if ($args.Count -lt 2) { Write-Error "请指定文件路径" }
            Invoke-Touch -FilePath $args[1]
        }

        "mv" {
            if ($args.Count -lt 3) { Write-Error "请指定源路径和目标路径" }
            Invoke-Move -Source $args[1] -Destination $args[2]
        }

        "cp" {
            $recursive = $args -contains "-r" -or $args -contains "-R" -or $args -contains "--recursive"
            $filteredArgs = $args | Where-Object { $_ -ne "-r" -and $_ -ne "-R" -and $_ -ne "--recursive" }

            if ($filteredArgs.Count -lt 3) { Write-Error "请指定源路径和目标路径" }
            $srcIdx = if ($recursive) { 1 } else { 1 }
            $destIdx = if ($recursive) { 2 } else { 2 }

            Invoke-Copy -Source $filteredArgs[$srcIdx] -Destination $filteredArgs[$destIdx] -Recursive:$recursive
        }

        "rm" {
            $recursive = $args -contains "-r" -or $args -contains "-R" -or $args -contains "--recursive"
            $force = $args -contains "-f" -or $args -contains "--force"
            $filteredArgs = $args | Where-Object { $_ -ne "-r" -and $_ -ne "-R" -and $_ -ne "--recursive" -and $_ -ne "-f" -and $_ -ne "--force" }

            if ($filteredArgs.Count -lt 2) { Write-Error "请指定要删除的路径" }
            Invoke-Remove -Path $filteredArgs[1] -Recursive:$recursive -Force:$force
        }

        "find" {
            if ($args.Count -lt 3) { Write-Error "请指定目录和搜索模式" }
            Invoke-Find -Directory $args[1] -Pattern $args[2]
        }

        "backup" {
            if ($args.Count -lt 2) { Write-Error "请指定要备份的路径" }
            $dest = if ($args.Count -gt 2) { $args[2] } else { $null }
            Invoke-Backup -Source $args[1] -Destination $dest
        }

        default {
            Write-Error "未知命令: $command`n使用 --help 查看帮助"
        }
    }
}

Main @args
