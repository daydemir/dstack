#!/usr/bin/env python3
"""Tests for check_public_privacy.py using only generic synthetic examples."""

import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(HERE)
SCRIPT = os.path.join(HERE, "check_public_privacy.py")
sys.path.insert(0, HERE)

import check_public_privacy as checker  # noqa: E402


def run_check(args, cwd=REPO_ROOT):
    return subprocess.run(
        [sys.executable, SCRIPT, *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )


class PrivacyRuleTests(unittest.TestCase):
    def test_catches_money_limit_in_skill_text(self):
        self.assertIn("money-limit", checker.rule_kinds("Set a $1/day budget for the skill."))

    def test_catches_credit_balance_in_skill_text(self):
        self.assertIn("credit-balance", checker.rule_kinds("Check the credit balance before running."))

    def test_catches_phrase_limits(self):
        for text in ("daily budget", "monthly limit", "spend limit", "spend cap"):
            self.assertIn("money-limit", checker.rule_kinds(text), text)

    def test_catches_inline_separator_limits(self):
        for text in ("budget: $50", "limit=$100", "credits: $200"):
            self.assertIn("money-limit", checker.rule_kinds(text), text)

    def test_catches_plural_credit_phrases(self):
        self.assertIn("money-limit", checker.rule_kinds("Use the $100 credits allowance."))
        self.assertIn("credit-balance", checker.rule_kinds("Check prepaid credits first."))

    def test_allows_ordinary_prose_and_shell_variables(self):
        clean = [
            "Read both files and explain the trade-off.",
            "Use at most 350k tokens in a session.",
            "Exit code 0 means success; exit code 1 means a finding.",
            "Run with $HOME and $PATH preserved.",
            "awk '{print $2}' prints the second field.",
            '{"id":"budget","label":"Under $0.10","x":"cost"}',
            "Each build names the $/day it removes.",
            "Check the token rate limit before retrying.",
        ]
        for text in clean:
            self.assertEqual(checker.rule_kinds(text), [], text)

    def test_exit_code_for_file_findings_hides_raw_content(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "SKILL.md")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("Use the $1/day budget.\n")
            result = run_check([path])
            self.assertEqual(result.returncode, 1)
            self.assertIn("money-limit", result.stdout)
            self.assertNotIn("$1/day", result.stdout)

    def test_clean_file_exits_zero(self):
        with tempfile.TemporaryDirectory() as directory:
            path = os.path.join(directory, "SKILL.md")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("Use $HOME and explain the result.\n")
            result = run_check([path])
            self.assertEqual(result.returncode, 0, result.stdout)


    def test_scan_paths_walks_directories(self):
        with tempfile.TemporaryDirectory() as directory:
            nested = os.path.join(directory, "nested")
            os.makedirs(os.path.join(nested, ".git"))
            with open(os.path.join(nested, "SKILL.md"), "w", encoding="utf-8") as handle:
                handle.write("Use the $1/day budget.\n")
            with open(os.path.join(nested, ".git", "config"), "w", encoding="utf-8") as handle:
                handle.write("budget: $50\n")
            findings = checker.scan_paths([directory], REPO_ROOT)
            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0][2], "money-limit")
            result = run_check([directory])
            self.assertEqual(result.returncode, 1)
            self.assertIn("money-limit", result.stdout)


class CommitRangeTests(unittest.TestCase):
    def make_repo(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        repo = directory.name
        git = ["git", "-C", repo]
        subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
        subprocess.run(git + ["config", "user.email", "test@example.com"], check=True)
        subprocess.run(git + ["config", "user.name", "Test User"], check=True)
        subprocess.run(git + ["commit", "--allow-empty", "-q", "-m", "Initial clean commit"], check=True)
        return repo

    def add_commit(self, repo, message):
        subprocess.run(
            ["git", "-C", repo, "commit", "--allow-empty", "-q", "-m", message],
            check=True,
        )
        return subprocess.run(
            ["git", "-C", repo, "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()

    def test_catches_money_limit_in_commit_message(self):
        repo = self.make_repo()
        sha = self.add_commit(repo, "Document the $1/day budget")
        result = run_check(["--commits", "HEAD~1..HEAD"], cwd=repo)
        self.assertEqual(result.returncode, 1)
        self.assertIn(sha, result.stdout)
        self.assertIn("money-limit", result.stdout)
        self.assertNotIn("$1/day", result.stdout)

    def test_catches_credit_balance_in_commit_message(self):
        repo = self.make_repo()
        sha = self.add_commit(repo, "Mention credit balance in docs")
        result = run_check(["--commits", "HEAD~1..HEAD"], cwd=repo)
        self.assertEqual(result.returncode, 1)
        self.assertIn(sha, result.stdout)
        self.assertIn("credit-balance", result.stdout)

    def test_clean_commit_range_passes(self):
        repo = self.make_repo()
        self.add_commit(repo, "Clarify session context rules")
        result = run_check(["--commits", "HEAD~1..HEAD"], cwd=repo)
        self.assertEqual(result.returncode, 0, result.stdout)


class LiveRepoTests(unittest.TestCase):
    def test_live_repo_tree_passes(self):
        result = run_check([])
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_deepseek_delegator_skill_passes(self):
        path = os.path.join(REPO_ROOT, "skills", "deepseek-delegator", "SKILL.md")
        result = run_check([path])
        self.assertEqual(result.returncode, 0, result.stdout)


if __name__ == "__main__":
    unittest.main()
