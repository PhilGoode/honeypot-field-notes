#!/usr/bin/env python3
# Copyright 2026 Phil Schuyler
# SPDX-License-Identifier: Apache-2.0
"""Fail closed when a public repository contains private configuration or secrets."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
MAX_SCAN_BYTES = 2 * 1024 * 1024
EXCLUDED_SCANNER_PATHS = {
    "scripts/verify-public-safe.sh",
    "scripts/verify_public_safe.py",
    ".github/workflows/public-safety.yml",
}

ENV_PATH = re.compile(r"(^|/)\.env($|\.)|(^|/)[^/]*\.env($|\.)", re.IGNORECASE)
SENSITIVE_PATH = re.compile(
    r"(^|/)(id_rsa|id_ed25519)$|\.(pem|key|p12|pfx|kdbx)$|(^|/)(credentials|secrets?)($|\.)",
    re.IGNORECASE,
)
SECRET_PATTERNS = {
    "private-key material": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "AWS-style access key": re.compile(r"(?:^|[^A-Z0-9])(?:AKIA|ASIA)[A-Z0-9]{16}(?:[^A-Z0-9]|$)"),
    "GitHub token": re.compile(r"(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})"),
    "OpenAI-style key": re.compile(r"sk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}"),
    "Google API key": re.compile(r"AIza[0-9A-Za-z_-]{35}"),
    "Slack token": re.compile(r"xox[baprs]-[0-9A-Za-z-]{10,}"),
    "credential-like assignment": re.compile(
        r"(?:api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret|webhook[_-]?secret|password|passwd)"
        r"\s*[:=]\s*[\"' ]?[A-Za-z0-9_./+=:@-]{12,}",
        re.IGNORECASE,
    ),
    "credential-bearing webhook URL": re.compile(
        r"https://(?:hooks\.slack\.com/services|discord(?:app)?\.com/api/webhooks)/[A-Za-z0-9_./-]+",
        re.IGNORECASE,
    ),
    "operator-specific absolute path": re.compile(r"(?:/Users/[^/\s]+|/home/phil)(?:/|$)"),
}


def git(*args: str, binary: bool = False) -> str | bytes:
    completed = subprocess.run(
        ["git", "-C", str(REPO_ROOT), *args],
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return completed.stdout if binary else completed.stdout.decode("utf-8", errors="replace")


def lines(value: str) -> list[str]:
    return [line for line in value.splitlines() if line]


def scan_text(path: str, data: bytes, scope: str, findings: set[tuple[str, str, str]]) -> None:
    if path in EXCLUDED_SCANNER_PATHS or len(data) > MAX_SCAN_BYTES:
        return
    text = data.decode("utf-8", errors="ignore")
    for label, pattern in SECRET_PATTERNS.items():
        if pattern.search(text):
            findings.add((scope, label, path))


def main() -> int:
    findings: set[tuple[str, str, str]] = set()

    current_paths = lines(git("ls-files", "--cached", "--others", "--exclude-standard"))
    for path in current_paths:
        if ENV_PATH.search(path):
            findings.add(("current", ".env-style path", path))
        if SENSITIVE_PATH.search(path):
            findings.add(("current", "credential or key-file path", path))
        candidate = REPO_ROOT / path
        if candidate.is_file():
            scan_text(path, candidate.read_bytes(), "current", findings)

    historical_paths = set(lines(git("log", "--all", "--name-only", "--format=")))
    for path in historical_paths:
        if ENV_PATH.search(path):
            findings.add(("history", ".env-style path", path))
        if SENSITIVE_PATH.search(path):
            findings.add(("history", "credential or key-file path", path))

    for object_line in lines(git("rev-list", "--objects", "--all")):
        object_id, separator, object_path = object_line.partition(" ")
        object_path = object_path if separator else "(unpathed-object)"
        if object_path in EXCLUDED_SCANNER_PATHS:
            continue
        if git("cat-file", "-t", object_id).strip() != "blob":
            continue
        if int(git("cat-file", "-s", object_id).strip()) > MAX_SCAN_BYTES:
            continue
        scan_text(object_path, git("cat-file", "-p", object_id, binary=True), "history", findings)

    if findings:
        for scope, label, path in sorted(findings):
            print(f"FAIL: {scope}: {label}: {path}", file=sys.stderr)
        print("PUBLIC_SAFETY_GATE=FAIL", file=sys.stderr)
        return 1

    print(f"PUBLIC_SAFETY_GATE=PASS FILES_SCANNED={len(current_paths)} HISTORY_PATHS={len(historical_paths)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
