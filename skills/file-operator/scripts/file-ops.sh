#!/bin/bash

################################################################################
# 文件系统操作脚本 - Bash 版本
#
# 使用方法:
#   ./file-ops.sh <command> [options...]
#
# 命令列表:
#   mkdir <path>          创建目录（支持多级）
#   touch <file>          创建空文件
#   mv <src> <dest>       移动/重命名文件
#   cp <src> <dest>       复制文件
#   rm <path>             删除文件或目录
#   find <dir> <pattern>  查找文件
#   backup <src> [dest]   备份文件或目录
################################################################################

set -euo pipefail

# 颜色定义
readonly COLOR_RESET='\033[0m'
readonly COLOR_GREEN='\033[32m'
readonly COLOR_RED='\033[31m'
readonly COLOR_YELLOW='\033[33m'
readonly COLOR_BLUE='\033[34m'
readonly COLOR_GRAY='\033[90m'

# 日志函数
log() {
    local color="${2:-$COLOR_RESET}"
    echo -e "${color}${1}${COLOR_RESET}"
}

success() {
    log "✓ ${1}" "$COLOR_GREEN"
}

error() {
    log "✗ ${1}" "$COLOR_RED"
    exit 1
}

info() {
    log "ℹ ${1}" "$COLOR_BLUE"
}

warn() {
    log "⚠ ${1}" "$COLOR_YELLOW"
}

# ==================== 命令实现 ====================

# 创建目录（支持多级）
cmd_mkdir() {
    local dir_path="$1"

    if [[ -z "$dir_path" ]]; then
        error "请指定目录路径"
    fi

    if [[ -e "$dir_path" ]]; then
        warn "目录已存在: $dir_path"
        return 0
    fi

    mkdir -p "$dir_path"
    success "创建目录: $dir_path"
}

# 创建空文件
cmd_touch() {
    local file_path="$1"

    if [[ -z "$file_path" ]]; then
        error "请指定文件路径"
    fi

    local dir_name
    dir_name=$(dirname "$file_path")

    if [[ ! -d "$dir_name" ]]; then
        mkdir -p "$dir_name"
    fi

    touch "$file_path"
    success "创建文件: $file_path"
}

# 移动/重命名文件
cmd_mv() {
    local src="$1"
    local dest="$2"

    if [[ -z "$src" ]] || [[ -z "$dest" ]]; then
        error "请指定源路径和目标路径"
    fi

    if [[ ! -e "$src" ]]; then
        error "源文件不存在: $src"
    fi

    mv "$src" "$dest"
    success "移动: $src → $dest"
}

# 复制文件
cmd_cp() {
    local recursive=false
    [[ "${1:-}" == "-r" ]] || [[ "${1:-}" == "-R" ]] || [[ "${1:-}" == "--recursive" ]] && recursive=true && shift

    local src="$1"
    local dest="$2"

    if [[ -z "$src" ]] || [[ -z "$dest" ]]; then
        error "请指定源路径和目标路径"
    fi

    if [[ ! -e "$src" ]]; then
        error "源文件不存在: $src"
    fi

    if [[ -d "$src" ]] && [[ "$recursive" != true ]]; then
        error "源是目录，请使用 -r 选项递归复制"
    fi

    if [[ "$recursive" == true ]]; then
        cp -r "$src" "$dest"
    else
        cp "$src" "$dest"
    fi

    success "复制: $src → $dest"
}

# 删除文件或目录
cmd_rm() {
    local recursive=false
    local force=false

    while [[ "${1:-}" == -* ]]; do
        case "$1" in
            -r|-R|--recursive) recursive=true ;;
            -f|--force) force=true ;;
            -rf) recursive=true; force=true ;;
        esac
        shift
    done

    local target="$1"

    if [[ -z "$target" ]]; then
        error "请指定要删除的路径"
    fi

    if [[ ! -e "$target" ]]; then
        if [[ "$force" == true ]]; then
            info "文件不存在，跳过: $target"
            return 0
        fi
        error "文件不存在: $target"
    fi

    if [[ -d "$target" ]] && [[ "$recursive" != true ]]; then
        error "目标是目录，请使用 -r 选项递归删除"
    fi

    if [[ "$recursive" == true ]]; then
        rm -rf "$target"
    else
        rm -f "$target"
    fi

    success "删除: $target"
}

# 查找文件
cmd_find() {
    local dir="$1"
    local pattern="$2"

    if [[ -z "$dir" ]] || [[ -z "$pattern" ]]; then
        error "请指定目录和搜索模式"
    fi

    if [[ ! -d "$dir" ]]; then
        error "目录不存在: $dir"
    fi

    local results
    results=$(find "$dir" -type f -name "$pattern" 2>/dev/null || true)

    if [[ -z "$results" ]]; then
        info "未找到匹配的文件"
        return 0
    fi

    echo -e "\n${COLOR_BLUE}找到以下文件:${COLOR_RESET}"
    echo "$results" | while read -r file; do
        echo -e "  ${COLOR_GRAY}${file}${COLOR_RESET}"
    done

    local count
    count=$(echo "$results" | wc -l)
    echo -e "\n共找到 ${count} 个文件\n"
}

# 备份文件或目录
cmd_backup() {
    local src="$1"
    local dest="${2:-}"

    if [[ -z "$src" ]]; then
        error "请指定要备份的路径"
    fi

    if [[ ! -e "$src" ]]; then
        error "源路径不存在: $src"
    fi

    if [[ -z "$dest" ]]; then
        dest="backup_$(date +%Y%m%d_%H%M%S)"
    fi

    local src_name
    src_name=$(basename "$src")
    local backup_path="$dest/$src_name"

    mkdir -p "$dest"

    if [[ -d "$src" ]]; then
        cp -r "$src" "$backup_path"
    else
        cp "$src" "$backup_path"
    fi

    success "备份完成: $backup_path"
}

# 显示帮助信息
show_help() {
    cat << EOF
${COLOR_BLUE}文件系统操作脚本${COLOR_RESET}

${COLOR_YELLOW}用法:${COLOR_RESET}
  ./file-ops.sh <command> [options...]

${COLOR_YELLOW}命令:${COLOR_RESET}
  ${COLOR_GREEN}mkdir <path>${COLOR_RESET}          创建目录（支持多级）
  ${COLOR_GREEN}touch <file>${COLOR_RESET}          创建空文件
  ${COLOR_GREEN}mv <src> <dest>${COLOR_RESET}       移动/重命名文件
  ${COLOR_GREEN}cp <src> <dest>${COLOR_RESET}       复制文件
  ${COLOR_GREEN}cp -r <src> <dest>${COLOR_RESET}    递归复制目录
  ${COLOR_GREEN}rm <path>${COLOR_RESET}             删除文件
  ${COLOR_GREEN}rm -r <path>${COLOR_RESET}          递归删除目录
  ${COLOR_GREEN}rm -f <path>${COLOR_RESET}          强制删除（忽略不存在）
  ${COLOR_GREEN}find <dir> <pattern>${COLOR_RESET}  查找文件（支持通配符）
  ${COLOR_GREEN}backup <src> [dest]${COLOR_RESET}   备份文件或目录

${COLOR_YELLOW}示例:${COLOR_RESET}
  ./file-ops.sh mkdir src/components
  ./file-ops.sh touch app.js
  ./file-ops.sh mv old.js new.js
  ./file-ops.sh cp -r src dist
  ./file-ops.sh rm -rf node_modules
  ./file-ops.sh find . "*.js"
  ./file-ops.sh backup src

${COLOR_YELLOW}选项:${COLOR_RESET}
  ${COLOR_GREEN}-h, --help${COLOR_RESET}             显示帮助信息
  ${COLOR_GREEN}-v, --version${COLOR_RESET}          显示版本信息

EOF
}

# 显示版本信息
show_version() {
    echo "file-ops v1.0.0"
}

# ==================== 主程序 ====================

main() {
    local command="${1:-}"

    case "$command" in
        "")
            show_help
            ;;
        -h|--help)
            show_help
            ;;
        -v|--version)
            show_version
            ;;
        mkdir)
            cmd_mkdir "${2:-}"
            ;;
        touch)
            cmd_touch "${2:-}"
            ;;
        mv)
            cmd_mv "${2:-}" "${3:-}"
            ;;
        cp)
            cmd_cp "${2:-}" "${3:-}" "${4:-}"
            ;;
        rm)
            cmd_rm "${2:-}" "${3:-}" "${4:-}"
            ;;
        find)
            cmd_find "${2:-}" "${3:-}"
            ;;
        backup)
            cmd_backup "${2:-}" "${3:-}"
            ;;
        *)
            error "未知命令: ${command}\n使用 --help 查看帮助"
            ;;
    esac
}

main "$@"
