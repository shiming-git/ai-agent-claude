#!/usr/bin/env python3
"""根据项目类型和目标任务输出建议命令。"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def detect_project_type(target: Path) -> str:
    if (target / "pom.xml").exists():
        return "maven"
    if (target / "build.gradle").exists() or (target / "build.gradle.kts").exists():
        return "gradle"
    if list(target.glob("*.java")) or list(target.rglob("*.java")):
        return "plain-java"
    return "unknown"


def wrapper_prefix(target: Path, project_type: str) -> str:
    if project_type == "maven":
        if (target / "mvnw.cmd").exists():
            return "mvnw.cmd"
        if (target / "mvnw").exists():
            return "./mvnw"
        return "mvn"

    if project_type == "gradle":
        if (target / "gradlew.bat").exists():
            return "gradlew.bat"
        if (target / "gradlew").exists():
            return "./gradlew"
        return "gradle"

    return ""


def suggest(project_type: str, task: str, target: Path) -> dict:
    task = task.lower().strip()
    prefix = wrapper_prefix(target, project_type)

    mapping = {
        "plain-java": {
            "build": ["javac Main.java"],
            "run": ["java Main"],
            "test": ["先确认是否有测试框架和测试入口"],
            "package": ["jar cvfe app.jar Main Main.class"],
            "deps": ["单文件项目通常无构建工具依赖树"],
        },
        "maven": {
            "build": [f"{prefix} clean package"],
            "run": [f"{prefix} spring-boot:run", "java -jar target/*.jar"],
            "test": [f"{prefix} test"],
            "package": [f"{prefix} clean package"],
            "deps": [f"{prefix} dependency:tree"],
        },
        "gradle": {
            "build": [f"{prefix} clean build"],
            "run": [f"{prefix} run", f"{prefix} bootRun", "java -jar build/libs/*.jar"],
            "test": [f"{prefix} test"],
            "package": [f"{prefix} clean build"],
            "deps": [f"{prefix} dependencies"],
        },
        "unknown": {
            "build": ["先确认项目类型，再决定构建命令"],
            "run": ["先确认项目类型，再决定运行命令"],
            "test": ["先确认项目类型，再决定测试命令"],
            "package": ["先确认项目类型，再决定打包命令"],
            "deps": ["先确认项目类型，再决定依赖分析命令"],
        },
    }

    commands = mapping.get(project_type, mapping["unknown"]).get(
        task,
        ["未识别任务，可用 build/run/test/package/deps"],
    )
    return {
        "project_type": project_type,
        "task": task,
        "commands": commands,
    }


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    task = sys.argv[2] if len(sys.argv) > 2 else "build"
    project_type = detect_project_type(target)
    print(json.dumps(suggest(project_type, task, target), ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
