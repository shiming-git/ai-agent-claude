#!/usr/bin/env python3
"""
文件系统操作脚本 - Python 版本

使用方法:
    python file_ops.py <command> [options...]

命令列表:
    mkdir <path>          创建目录（支持多级）
    touch <file>          创建空文件
    mv <src> <dest>       移动/重命名文件
    cp <src> <dest>       复制文件
    rm <path>             删除文件或目录
    find <dir> <pattern>  查找文件（支持通配符和正则）
    backup <src> [dest]   备份文件或目录
    rename <dir> <pattern> <replacement>  批量重命名
    size <path>           显示文件或目录大小
    tree <path>           显示目录树结构

依赖:
    - Python 3.6+ （全部使用标准库，无需安装第三方包）
    - 可选: colorama （Windows 终端颜色增强）

作者: Claude Code
版本: 1.0.0
"""

import argparse
import os
import sys
import shutil
import glob
import re
from pathlib import Path
from datetime import datetime
from typing import List, Optional, Tuple
import json

# ==================== 版本检查 ====================

if sys.version_info < (3, 6):
    print(f"错误: 需要 Python 3.6 或更高版本，当前版本: {sys.version}")
    sys.exit(1)

# ==================== 可选依赖：colorama ====================

# Windows 终端颜色增强（可选）
try:
    import colorama
    colorama.init(autoreset=True)
    HAS_COLORAMA = True
except ImportError:
    HAS_COLORAMA = False

# ==================== 颜色输出 ====================

class Colors:
    """终端颜色代码"""
    RESET = '\033[0m'
    GREEN = '\033[32m'
    RED = '\033[31m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    CYAN = '\033[36m'
    GRAY = '\033[90m'
    BOLD = '\033[1m'


def colored(msg: str, color: str = Colors.RESET) -> str:
    """返回带颜色的消息"""
    return f"{color}{msg}{Colors.RESET}"


def log(message: str, color: str = Colors.RESET):
    """输出带颜色的日志"""
    print(colored(message, color))


def success(message: str):
    """输出成功消息"""
    log(f"✓ {message}", Colors.GREEN)


def error(message: str):
    """输出错误消息并退出"""
    log(f"✗ {message}", Colors.RED)
    sys.exit(1)


def info(message: str):
    """输出信息消息"""
    log(f"ℹ {message}", Colors.BLUE)


def warn(message: str):
    """输出警告消息"""
    log(f"⚠ {message}", Colors.YELLOW)


# ==================== 文件操作函数 ====================

def mkdir(path: str, parents: bool = True, exist_ok: bool = True):
    """
    创建目录

    Args:
        path: 目录路径
        parents: 是否创建父目录
        exist_ok: 目录已存在时是否忽略
    """
    try:
        Path(path).mkdir(parents=parents, exist_ok=exist_ok)
        success(f"创建目录: {path}")
    except Exception as e:
        error(f"创建目录失败: {e}")


def touch(file_path: str):
    """
    创建空文件

    Args:
        file_path: 文件路径
    """
    try:
        path = Path(file_path)
        # 确保父目录存在
        path.parent.mkdir(parents=True, exist_ok=True)
        # 创建文件或更新时间戳
        if path.exists():
            path.touch()
        else:
            path.write_text("")
        success(f"创建文件: {file_path}")
    except Exception as e:
        error(f"创建文件失败: {e}")


def mv(src: str, dest: str):
    """
    移动/重命名文件

    Args:
        src: 源路径
        dest: 目标路径
    """
    try:
        src_path = Path(src)
        if not src_path.exists():
            error(f"源文件不存在: {src}")

        shutil.move(src, dest)
        success(f"移动: {src} → {dest}")
    except Exception as e:
        error(f"移动失败: {e}")


def cp(src: str, dest: str, recursive: bool = False):
    """
    复制文件

    Args:
        src: 源路径
        dest: 目标路径
        recursive: 是否递归复制目录
    """
    try:
        src_path = Path(src)
        if not src_path.exists():
            error(f"源文件不存在: {src}")

        if src_path.is_dir():
            if not recursive:
                error("源是目录，请使用 -r 选项递归复制")
            if Path(dest).exists():
                dest = str(Path(dest) / src_path.name)
            shutil.copytree(src, dest, dirs_exist_ok=True)
        else:
            # 确保目标目录存在
            Path(dest).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)

        success(f"复制: {src} → {dest}")
    except Exception as e:
        error(f"复制失败: {e}")


def rm(target: str, recursive: bool = False, force: bool = False):
    """
    删除文件或目录

    Args:
        target: 目标路径
        recursive: 是否递归删除目录
        force: 是否强制删除（忽略不存在）
    """
    try:
        path = Path(target)

        if not path.exists():
            if force:
                info(f"文件不存在，跳过: {target}")
                return
            error(f"文件不存在: {target}")

        if path.is_dir():
            if not recursive:
                error("目标是目录，请使用 -r 选项递归删除")
            shutil.rmtree(target)
        else:
            path.unlink()

        success(f"删除: {target}")
    except Exception as e:
        error(f"删除失败: {e}")


def find(directory: str, pattern: str, use_regex: bool = False,
         show_size: bool = False, show_type: bool = False) -> List[Path]:
    """
    查找文件

    Args:
        directory: 搜索目录
        pattern: 搜索模式（支持通配符或正则）
        use_regex: 是否使用正则表达式
        show_size: 是否显示文件大小
        show_type: 是否显示文件类型

    Returns:
        匹配的文件列表
    """
    try:
        dir_path = Path(directory)
        if not dir_path.exists():
            error(f"目录不存在: {directory}")

        results = []

        if use_regex:
            # 使用正则表达式
            regex = re.compile(pattern)
            for item in dir_path.rglob("*"):
                if item.is_file() and regex.search(item.name):
                    results.append(item)
        else:
            # 使用通配符
            for item in dir_path.rglob(pattern):
                if item.is_file():
                    results.append(item)

        if not results:
            info("未找到匹配的文件")
            return []

        # 显示结果
        print(colored("\n找到以下文件:", Colors.BLUE))
        for item in results:
            line = f"  {item}"
            if show_type:
                line += colored(f" [{item.suffix}]", Colors.CYAN)
            if show_size:
                size = format_size(item.stat().st_size)
                line += colored(f" ({size})", Colors.GRAY)
            print(line)

        print(colored(f"\n共找到 {len(results)} 个文件\n", Colors.CYAN))

        return results

    except Exception as e:
        error(f"查找失败: {e}")


def backup(src: str, dest: Optional[str] = None):
    """
    备份文件或目录

    Args:
        src: 源路径
        dest: 目标路径（可选，默认为带时间戳的 backup 目录）
    """
    try:
        src_path = Path(src)
        if not src_path.exists():
            error(f"源路径不存在: {src}")

        if dest is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            dest = f"backup_{timestamp}"

        dest_path = Path(dest) / src_path.name

        # 创建目标目录
        dest_path.parent.mkdir(parents=True, exist_ok=True)

        if src_path.is_dir():
            shutil.copytree(src, dest_path, dirs_exist_ok=True)
        else:
            shutil.copy2(src, dest_path)

        success(f"备份完成: {dest_path}")
    except Exception as e:
        error(f"备份失败: {e}")


def batch_rename(directory: str, pattern: str, replacement: str,
                 use_regex: bool = False, dry_run: bool = False):
    """
    批量重命名文件

    Args:
        directory: 目录路径
        pattern: 要替换的模式
        replacement: 替换内容
        use_regex: 是否使用正则表达式
        dry_run: 是否只预览不执行
    """
    try:
        dir_path = Path(directory)
        if not dir_path.exists():
            error(f"目录不存在: {directory}")

        changes = []

        for item in dir_path.iterdir():
            old_name = item.name

            if use_regex:
                new_name = re.sub(pattern, replacement, old_name)
            else:
                new_name = old_name.replace(pattern, replacement)

            if new_name != old_name:
                old_path = item
                new_path = item.parent / new_name
                changes.append((old_path, new_path))

        if not changes:
            info("没有需要重命名的文件")
            return

        # 显示将要进行的更改
        print(colored("\n将要进行以下更改:", Colors.YELLOW))
        for old, new in changes:
            print(f"  {old} → {new}")

        if dry_run:
            info("预览模式，未执行更改")
            return

        # 确认
        confirm = input(colored("\n确认执行? (y/N): ", Colors.YELLOW))
        if confirm.lower() != 'y':
            info("已取消")
            return

        # 执行重命名
        for old_path, new_path in changes:
            old_path.rename(new_path)

        success(f"完成重命名 {len(changes)} 个文件")

    except Exception as e:
        error(f"批量重命名失败: {e}")


def get_size(path: str) -> int:
    """
    获取文件或目录的大小

    Args:
        path: 路径

    Returns:
        大小（字节）
    """
    path_obj = Path(path)

    if path_obj.is_file():
        return path_obj.stat().st_size

    if path_obj.is_dir():
        total = 0
        for item in path_obj.rglob("*"):
            if item.is_file():
                total += item.stat().st_size
        return total

    return 0


def format_size(size: int) -> str:
    """
    格式化文件大小

    Args:
        size: 字节数

    Returns:
        格式化后的大小字符串
    """
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def show_size(path: str, human_readable: bool = True):
    """
    显示文件或目录大小

    Args:
        path: 路径
        human_readable: 是否使用人类可读格式
    """
    try:
        path_obj = Path(path)
        if not path_obj.exists():
            error(f"路径不存在: {path}")

        size = get_size(path)

        if human_readable:
            print(f"{path}: {format_size(size)}")
        else:
            print(f"{path}: {size} bytes")

    except Exception as e:
        error(f"获取大小失败: {e}")


def show_tree(directory: str, max_depth: Optional[int] = None,
              show_hidden: bool = False, show_size: bool = False):
    """
    显示目录树结构

    Args:
        directory: 目录路径
        max_depth: 最大显示深度
        show_hidden: 是否显示隐藏文件
        show_size: 是否显示文件大小
    """
    try:
        dir_path = Path(directory)
        if not dir_path.exists():
            error(f"目录不存在: {directory}")

        def print_tree(path: Path, prefix: str = "", depth: int = 0):
            if max_depth is not None and depth > max_depth:
                return

            try:
                items = sorted(path.iterdir(), key=lambda x: (not x.is_dir(), x.name))
                if not show_hidden:
                    items = [i for i in items if not i.name.startswith('.')]

                for i, item in enumerate(items):
                    is_last = i == len(items) - 1
                    current_prefix = "└── " if is_last else "├── "
                    line = prefix + current_prefix + item.name

                    if show_size and item.is_file():
                        line += colored(f" ({format_size(item.stat().st_size)})", Colors.GRAY)

                    if item.is_dir():
                        print(colored(line, Colors.BLUE))
                    else:
                        print(line)

                    if item.is_dir():
                        next_prefix = prefix + ("    " if is_last else "│   ")
                        print_tree(item, next_prefix, depth + 1)

            except PermissionError:
                pass

        print(colored(f"\n{directory}", Colors.BOLD))
        print_tree(dir_path)
        print()

    except Exception as e:
        error(f"显示目录树失败: {e}")


# ==================== 主程序 ====================

def main():
    parser = argparse.ArgumentParser(
        description="文件系统操作脚本 - Python 版本",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python file_ops.py mkdir src/components
  python file_ops.py touch app.js
  python file_ops.py mv old.js new.js
  python file_ops.py cp -r src dist
  python file_ops.py rm -rf node_modules
  python file_ops.py find . "*.js"
  python file_ops.py backup src
  python file_ops.py rename . "old" "new"
  python file_ops.py size .
  python file_ops.py tree src
        """
    )

    subparsers = parser.add_subparsers(dest='command', help='可用命令')

    # mkdir 命令
    mkdir_parser = subparsers.add_parser('mkdir', help='创建目录')
    mkdir_parser.add_argument('path', help='目录路径')

    # touch 命令
    touch_parser = subparsers.add_parser('touch', help='创建空文件')
    touch_parser.add_argument('file', help='文件路径')

    # mv 命令
    mv_parser = subparsers.add_parser('mv', help='移动/重命名文件')
    mv_parser.add_argument('src', help='源路径')
    mv_parser.add_argument('dest', help='目标路径')

    # cp 命令
    cp_parser = subparsers.add_parser('cp', help='复制文件')
    cp_parser.add_argument('src', help='源路径')
    cp_parser.add_argument('dest', help='目标路径')
    cp_parser.add_argument('-r', '-R', '--recursive', action='store_true',
                           help='递归复制目录')

    # rm 命令
    rm_parser = subparsers.add_parser('rm', help='删除文件或目录')
    rm_parser.add_argument('path', help='文件或目录路径')
    rm_parser.add_argument('-r', '-R', '--recursive', action='store_true',
                           help='递归删除目录')
    rm_parser.add_argument('-f', '--force', action='store_true',
                           help='强制删除（忽略不存在）')

    # find 命令
    find_parser = subparsers.add_parser('find', help='查找文件')
    find_parser.add_argument('directory', help='搜索目录')
    find_parser.add_argument('pattern', help='搜索模式（支持通配符）')
    find_parser.add_argument('--regex', action='store_true',
                             help='使用正则表达式')
    find_parser.add_argument('--size', action='store_true',
                             help='显示文件大小')
    find_parser.add_argument('--type', action='store_true',
                             help='显示文件类型')

    # backup 命令
    backup_parser = subparsers.add_parser('backup', help='备份文件或目录')
    backup_parser.add_argument('src', help='源路径')
    backup_parser.add_argument('dest', nargs='?', help='目标路径（可选）')

    # rename 命令
    rename_parser = subparsers.add_parser('rename', help='批量重命名文件')
    rename_parser.add_argument('directory', help='目录路径')
    rename_parser.add_argument('pattern', help='要替换的模式')
    rename_parser.add_argument('replacement', help='替换内容')
    rename_parser.add_argument('--regex', action='store_true',
                               help='使用正则表达式')
    rename_parser.add_argument('--dry-run', action='store_true',
                               help='预览模式，不执行更改')

    # size 命令
    size_parser = subparsers.add_parser('size', help='显示文件或目录大小')
    size_parser.add_argument('path', help='文件或目录路径')
    size_parser.add_argument('--bytes', action='store_true',
                             help='以字节显示')

    # tree 命令
    tree_parser = subparsers.add_parser('tree', help='显示目录树结构')
    tree_parser.add_argument('directory', nargs='?', default='.', help='目录路径')
    tree_parser.add_argument('-d', '--depth', type=int, help='最大显示深度')
    tree_parser.add_argument('-a', '--all', action='store_true',
                             help='显示隐藏文件')
    tree_parser.add_argument('-s', '--size', action='store_true',
                             help='显示文件大小')

    # 解析参数
    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    # 执行命令
    if args.command == 'mkdir':
        mkdir(args.path)

    elif args.command == 'touch':
        touch(args.file)

    elif args.command == 'mv':
        mv(args.src, args.dest)

    elif args.command == 'cp':
        cp(args.src, args.dest, recursive=args.recursive)

    elif args.command == 'rm':
        rm(args.path, recursive=args.recursive, force=args.force)

    elif args.command == 'find':
        find(args.directory, args.pattern,
             use_regex=args.regex,
             show_size=args.size,
             show_type=args.type)

    elif args.command == 'backup':
        backup(args.src, args.dest)

    elif args.command == 'rename':
        batch_rename(args.directory, args.pattern, args.replacement,
                    use_regex=args.regex, dry_run=args.dry_run)

    elif args.command == 'size':
        show_size(args.path, human_readable=not args.bytes)

    elif args.command == 'tree':
        show_tree(args.directory, max_depth=args.depth,
                 show_hidden=args.all, show_size=args.size)


if __name__ == '__main__':
    main()
