#!/usr/bin/env python3
"""检测 Java 项目类型和常见构建入口。"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def detect_project(target: Path) -> dict:
    result = {
        "path": str(target.resolve()),
        "exists": target.exists(),
        "is_dir": target.is_dir(),
        "project_type": "unknown",
        "build_files": [],
        "wrappers": [],
        "source_roots": [],
    }

    if not target.exists() or not target.is_dir():
        return result

    build_files = []
    wrappers = []
    source_roots = []

    if (target / "pom.xml").exists():
        build_files.append("pom.xml")
        result["project_type"] = "maven"

    if (target / "build.gradle").exists():
        build_files.append("build.gradle")
        result["project_type"] = "gradle"

    if (target / "build.gradle.kts").exists():
        build_files.append("build.gradle.kts")
        result["project_type"] = "gradle-kts"

    for name in ("mvnw", "mvnw.cmd", "gradlew", "gradlew.bat"):
        if (target / name).exists():
            wrappers.append(name)

    for candidate in (
        "src/main/java",
        "src/test/java",
        "src",
    ):
        path = target / candidate
        if path.exists():
            source_roots.append(candidate)

    if result["project_type"] == "unknown":
        java_files = list(target.rglob("*.java"))
        if java_files:
            result["project_type"] = "plain-java"

    result["build_files"] = build_files
    result["wrappers"] = wrappers
    result["source_roots"] = source_roots
    return result


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    result = detect_project(target)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
