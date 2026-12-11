#!/usr/bin/env python3
"""Run all CPU/stdlib tests and write machine/readable result reports."""

from __future__ import annotations

import io
import json
import platform
import sys
import time
import traceback
import unittest
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent


class RecordingResult(unittest.TextTestResult):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.records: list[dict[str, Any]] = []
        self._starts: dict[str, float] = {}

    def startTest(self, test: unittest.case.TestCase) -> None:
        self._starts[test.id()] = time.perf_counter()
        super().startTest(test)

    def _record(self, test: unittest.case.TestCase, status: str, detail: str = "") -> None:
        elapsed = time.perf_counter() - self._starts.pop(test.id(), time.perf_counter())
        self.records.append(
            {
                "id": test.id(),
                "description": test.shortDescription() or "",
                "status": status,
                "elapsed_seconds": round(elapsed, 6),
                "detail": detail,
            }
        )

    def addSuccess(self, test: unittest.case.TestCase) -> None:
        super().addSuccess(test)
        self._record(test, "PASS")

    def addFailure(self, test: unittest.case.TestCase, err: tuple[type, BaseException, object]) -> None:
        super().addFailure(test, err)
        self._record(test, "FAIL", "".join(traceback.format_exception(*err)))

    def addError(self, test: unittest.case.TestCase, err: tuple[type, BaseException, object]) -> None:
        super().addError(test, err)
        self._record(test, "ERROR", "".join(traceback.format_exception(*err)))

    def addSkip(self, test: unittest.case.TestCase, reason: str) -> None:
        super().addSkip(test, reason)
        self._record(test, "SKIP", reason)


def markdown_table(report: dict[str, Any]) -> str:
    lines = [
        "# Synthetic Action Semantics Test Results",
        "",
        f"- Status: **{report['summary']['status']}**",
        f"- Command: `{report['command']}`",
        f"- Tests: {report['summary']['tests_run']} total; "
        f"{report['summary']['passed']} passed; {report['summary']['failed']} failed; "
        f"{report['summary']['errors']} errors; {report['summary']['skipped']} skipped",
        f"- Elapsed: {report['summary']['elapsed_seconds']:.6f} s",
        f"- Runtime: {report['runtime']['python_implementation']} "
        f"{report['runtime']['python_version']} on {report['runtime']['platform']}",
        "- Execution: CPU only; Python standard library only; no model forward; synthetic data only",
        "",
        "| # | Status | Test | Description | Seconds |",
        "|---:|:---:|---|---|---:|",
    ]
    for index, item in enumerate(report["tests"], start=1):
        test_id = item["id"].replace("|", "\\|")
        description = item["description"].replace("|", "\\|")
        lines.append(
            f"| {index} | {item['status']} | `{test_id}` | {description} | "
            f"{item['elapsed_seconds']:.6f} |"
        )
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    loader = unittest.TestLoader()
    suite = loader.discover(str(ROOT / "tests"), pattern="test_*.py")
    capture = io.StringIO()
    runner = unittest.TextTestRunner(stream=capture, verbosity=2, resultclass=RecordingResult)
    started = datetime.now(timezone.utc)
    start_clock = time.perf_counter()
    result: RecordingResult = runner.run(suite)  # type: ignore[assignment]
    elapsed = time.perf_counter() - start_clock
    finished = datetime.now(timezone.utc)

    failed = len(result.failures)
    errors = len(result.errors)
    skipped = len(result.skipped)
    passed = result.testsRun - failed - errors - skipped
    report = {
        "schema_version": 1,
        "command": "python3 run_tests.py",
        "started_utc": started.isoformat(),
        "finished_utc": finished.isoformat(),
        "runtime": {
            "python_implementation": platform.python_implementation(),
            "python_version": platform.python_version(),
            "python_full_version": sys.version.replace("\n", " "),
            "platform": platform.platform(),
        },
        "constraints": {
            "cpu_only": True,
            "stdlib_only": True,
            "synthetic_data_only": True,
            "external_source_imports": False,
            "model_forward": False,
            "network_used": False,
        },
        "fixture_seed": 20261024,
        "summary": {
            "status": "PASS" if result.wasSuccessful() else "FAIL",
            "tests_run": result.testsRun,
            "passed": passed,
            "failed": failed,
            "errors": errors,
            "skipped": skipped,
            "elapsed_seconds": round(elapsed, 6),
        },
        "tests": result.records,
        "unittest_output": capture.getvalue(),
    }

    (ROOT / "test_results.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    table = markdown_table(report)
    (ROOT / "TEST_RESULTS.md").write_text(table, encoding="utf-8")
    print(table, end="")
    if not result.wasSuccessful():
        print("\nFull unittest output:\n" + capture.getvalue(), file=sys.stderr)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main())

