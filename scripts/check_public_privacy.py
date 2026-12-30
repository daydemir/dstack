#!/usr/bin/env python3
"""Fail when a public skill or commit message exposes a private money limit or credit balance."""

import argparse
import os
import re
import subprocess
import sys

CURRENCY = r"(?:\$|€|£|\bUSD\s*)"
AMOUNT = r"\d[\d,]*(?:\.\d+)?[kKmM]?"
RATE = (
    r"(?:\s*/\s*(?:day|d|mo|month|yr|year|wk|week|hr|hour)(?![A-Za-z])"
    r"|\s+per\s+(?:day|month|year|week|hour)\b)"
)

MONEY_LIMIT_PATTERNS = [
    re.compile(CURRENCY + r"\s*" + AMOUNT + RATE, re.IGNORECASE),
    re.compile(
        CURRENCY
        + r"\s*"
        + AMOUNT
        + r"\s+(?:(?:daily|monthly|weekly|yearly|annual|hard|soft|total|max|maximum|min|minimum|spending|usage|credit)\s+){0,2}"
        + r"(?:budget|limit|cap|spend|allowance|allotment|plan|credits?)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:budget|limit|cap|spend|allowance|allotment|plan|credit)s?\s*"
        + r"(?:(?:is|of|at|to|was|set|up|for|:|=)\s*){0,4}"
        + CURRENCY
        + r"\s*"
        + AMOUNT,
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:daily|monthly|weekly|yearly|annual)\s+(?:budget|allowance|allotment)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\b(?:daily|monthly|yearly|annual)\s+(?:limit|cap)\b", re.IGNORECASE),
    re.compile(r"\b(?:spend|spending|credit)\s+(?:limit|cap|allowance)\b", re.IGNORECASE),
    re.compile(r"\bbudget\s+(?:limit|cap)\b", re.IGNORECASE),
]

CREDIT_BALANCE_PATTERNS = [
    re.compile(r"\bcredit\s+balance\b", re.IGNORECASE),
    re.compile(r"\bcredits?\s+(?:left|remaining)\b", re.IGNORECASE),
    re.compile(r"\bremaining\s+credits?\b", re.IGNORECASE),
    re.compile(r"\bmonthly\s+credits\b", re.IGNORECASE),
    re.compile(r"\bprepaid\s+credits?\b", re.IGNORECASE),
    re.compile(r"\bdeploy\s+credits?\b", re.IGNORECASE),
    re.compile(r"\ballotments?\b", re.IGNORECASE),
]

RULES = [
    ("money-limit", MONEY_LIMIT_PATTERNS),
    ("credit-balance", CREDIT_BALANCE_PATTERNS),
]


def rule_kinds(text):
    """Return rule kinds matched anywhere in text, in stable order."""
    matches = []
    for kind, patterns in RULES:
        if any(pattern.search(text) for pattern in patterns):
            matches.append(kind)
    return matches


def scan_text(text):
    """Yield (line_number, rule_kind) for each matching line."""
    for line_number, line in enumerate(text.splitlines(), start=1):
        for kind in rule_kinds(line):
            yield line_number, kind


def is_binary(data):
    return b"\0" in data


def iter_scan_paths(paths, root):
    for path in paths:
        full_path = path if os.path.isabs(path) else os.path.join(root, path)
        if os.path.isdir(full_path):
            for current, dirs, files in os.walk(full_path):
                dirs[:] = sorted(directory for directory in dirs if directory != ".git")
                for name in sorted(files):
                    full_file = os.path.join(current, name)
                    rel = os.path.relpath(full_file, full_path)
                    yield os.path.join(path, rel), full_file
        else:
            yield path, full_path


def scan_paths(paths, root):
    findings = []
    for path, full_path in iter_scan_paths(paths, root):
        try:
            with open(full_path, "rb") as handle:
                data = handle.read()
        except OSError:
            continue
        if is_binary(data):
            continue
        text = data.decode("utf-8", errors="replace")
        for line_number, kind in scan_text(text):
            findings.append((path, line_number, kind))
    return findings


def git_root():
    result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return None
    return result.stdout.strip()


def tracked_default_paths(root):
    result = subprocess.run(
        ["git", "-C", root, "ls-files", "--", "skills", "user"],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode == 0:
        return [line for line in result.stdout.splitlines() if line]
    paths = []
    for directory in ("skills", "user"):
        base = os.path.join(root, directory)
        for current, _dirs, files in os.walk(base):
            for name in sorted(files):
                paths.append(os.path.relpath(os.path.join(current, name), root))
    return sorted(paths)


def scan_commits(root, commit_range):
    result = subprocess.run(
        ["git", "-C", root, "log", "-z", "--format=%H%n%B", commit_range],
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        sys.stderr.write(result.stderr)
        raise SystemExit(2)
    findings = []
    for entry in result.stdout.split("\0"):
        entry = entry.lstrip("\n")
        if not entry.strip():
            continue
        sha, _, message = entry.partition("\n")
        for kind in rule_kinds(message):
            findings.append((sha, None, kind))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check public skills and commit messages for private money limits or credit balances."
    )
    parser.add_argument("paths", nargs="*", help="Files or directories to scan instead of tracked skills/ and user/.")
    parser.add_argument("--commits", metavar="RANGE", help="Git revision range whose commit messages to scan.")
    args = parser.parse_args(argv)

    root = git_root() or os.getcwd()
    paths = args.paths if args.paths else tracked_default_paths(root)
    findings = scan_paths(paths, root)
    if args.commits:
        if git_root() is None:
            sys.stderr.write("--commits requires a git repository\n")
            return 2
        findings.extend(scan_commits(root, args.commits))

    for path, line_number, kind in findings:
        if line_number is None:
            print(f"{path}: {kind}")
        else:
            print(f"{path}:{line_number}: {kind}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
