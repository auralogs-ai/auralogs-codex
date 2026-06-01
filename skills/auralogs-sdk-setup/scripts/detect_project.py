#!/usr/bin/env python3
"""Detect likely Auralogs SDK targets in a project directory."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def exists(root: Path, *names: str) -> bool:
    return any((root / name).exists() for name in names)


def package_manager(root: Path) -> str | None:
    if (root / "pnpm-lock.yaml").exists():
        return "pnpm"
    if (root / "yarn.lock").exists():
        return "yarn"
    if (root / "package-lock.json").exists():
        return "npm"
    if (root / "bun.lockb").exists() or (root / "bun.lock").exists():
        return "bun"
    return None


def detect(root: Path) -> dict[str, object]:
    stacks: list[dict[str, object]] = []

    if (root / "package.json").exists():
        stacks.append({
            "stack": "javascript",
            "confidence": "high",
            "package_manager": package_manager(root) or "npm",
            "signals": [name for name in ["package.json", "pnpm-lock.yaml", "yarn.lock", "package-lock.json", "bun.lockb", "bun.lock"] if (root / name).exists()],
        })

    if exists(root, "pyproject.toml", "requirements.txt", "setup.py"):
        manager = "pip"
        pyproject = root / "pyproject.toml"
        if pyproject.exists():
            text = pyproject.read_text(encoding="utf-8", errors="ignore")
            if "[tool.poetry]" in text:
                manager = "poetry"
            elif "[tool.uv]" in text or (root / "uv.lock").exists():
                manager = "uv"
            elif "[tool.pdm]" in text:
                manager = "pdm"
        stacks.append({
            "stack": "python",
            "confidence": "high",
            "package_manager": manager,
            "signals": [name for name in ["pyproject.toml", "requirements.txt", "setup.py", "uv.lock"] if (root / name).exists()],
        })

    if exists(root, "pom.xml", "build.gradle", "build.gradle.kts"):
        if (root / "pom.xml").exists():
            manager = "maven"
        elif (root / "gradlew").exists():
            manager = "gradle-wrapper"
        else:
            manager = "gradle"
        stacks.append({
            "stack": "java",
            "confidence": "high",
            "package_manager": manager,
            "signals": [name for name in ["pom.xml", "build.gradle", "build.gradle.kts", "gradlew"] if (root / name).exists()],
        })

    if (root / "go.mod").exists():
        stacks.append({
            "stack": "go",
            "confidence": "high",
            "package_manager": "go",
            "signals": ["go.mod"],
        })

    if (root / "Cargo.toml").exists():
        stacks.append({
            "stack": "rust",
            "confidence": "high",
            "package_manager": "cargo",
            "signals": ["Cargo.toml"],
        })

    if exists(root, "Package.swift", "*.xcodeproj", "*.xcworkspace"):
        signals = ["Package.swift"] if (root / "Package.swift").exists() else []
        signals.extend(path.name for path in root.glob("*.xcodeproj"))
        signals.extend(path.name for path in root.glob("*.xcworkspace"))
        stacks.append({
            "stack": "swift",
            "confidence": "medium",
            "package_manager": "swift-package-manager",
            "signals": signals,
        })

    if (root / "project.godot").exists():
        stacks.append({
            "stack": "godot",
            "confidence": "high",
            "package_manager": "godot-addon",
            "signals": ["project.godot"],
        })

    return {
        "root": str(root),
        "stacks": stacks,
        "needs_choice": len(stacks) > 1,
    }


def main() -> int:
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not root.exists() or not root.is_dir():
        print(json.dumps({"error": f"not a directory: {root}"}))
        return 2
    print(json.dumps(detect(root), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
