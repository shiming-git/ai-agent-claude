#!/usr/bin/env python3
"""检查 Java / Maven / Gradle 工具链是否可用。"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys


COMMANDS = {
    "java": ["java", "-version"],
    "javac": ["javac", "-version"],
    "mvn": ["mvn", "-version"],
    "gradle": ["gradle", "-version"],
}


def run_command(command: list[str]) -> dict:
    try:
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=15,
            check=False,
        )
        output = (completed.stdout or completed.stderr).strip()
        return {
            "available": True,
            "exit_code": completed.returncode,
            "output": output.splitlines()[:6],
        }
    except Exception as exc:  # pragma: no cover
        return {
            "available": False,
            "error": str(exc),
        }


def main() -> int:
    result: dict[str, object] = {}
    for name, command in COMMANDS.items():
        path = shutil.which(name)
        if not path:
            result[name] = {"available": False, "path": None}
            continue
        info = run_command(command)
        info["path"] = path
        result[name] = info

    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
