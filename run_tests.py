"""CLI runner for Super Office 12 Android Automation Tests on LDPlayer."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
import webbrowser
from datetime import datetime
from pathlib import Path
from typing import List

from config.settings import BASE_DIR, REPORTS_DIR
from core.ldplayer import LDPlayerManager

MODULE_FILES = {
    "superwriter": "tests/modules/test_superwriter.py",
    "supersens": "tests/modules/test_supersens.py",
    "supersheet": "tests/modules/test_supersheet.py",
    "superslide": "tests/modules/test_superslide.py",
    "supermail": "tests/modules/test_supermail.py",
    "supernote": "tests/modules/test_supernote.py",
    "supermeeting": "tests/modules/test_supermeeting.py",
    "superchat": "tests/modules/test_superchat.py",
    "files": "tests/modules/test_files.py",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run Super Office 12 Android automation tests on LDPlayer."
    )
    parser.add_argument(
        "--suite",
        choices=["all", "smoke", "regression", "e2e", "sequential"],
        default="sequential",
        help="Suite mode: 'sequential' runs each module one-by-one (default: sequential).",
    )
    parser.add_argument(
        "--module",
        choices=list(MODULE_FILES.keys()),
        default=None,
        help="Run a single specific module suite (30+ test cases).",
    )
    parser.add_argument(
        "--index",
        type=int,
        default=0,
        help="LDPlayer instance index (default: 0).",
    )
    parser.add_argument(
        "--serial",
        default="emulator-5554",
        help="ADB device serial (default: emulator-5554).",
    )
    parser.add_argument(
        "--open-report",
        action="store_true",
        help="Open generated HTML report(s) in browser after completion.",
    )
    return parser.parse_args()


def _run_pytest(targets: List[str], report_path: Path, marker: str | None = None) -> int:
    cmd = [
        sys.executable,
        "-m",
        "pytest",
        *targets,
        f"--html={report_path}",
        "--self-contained-html",
    ]
    if marker:
        cmd.extend(["-m", marker])
    print(f"\n[Runner] Executing: {' '.join(cmd)}")
    res = subprocess.run(cmd, cwd=str(BASE_DIR), check=False)
    print(f"[Runner] HTML Report saved to: {report_path}")
    return res.returncode


def main() -> int:
    args = parse_args()
    os.environ["LDPLAYER_INDEX"] = str(args.index)
    os.environ["ANDROID_SERIAL"] = args.serial

    LDPlayerManager()
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    if args.module:
        report_path = REPORTS_DIR / f"report_{args.module}_{timestamp}.html"
        rc = _run_pytest([MODULE_FILES[args.module]], report_path)
        if args.open_report and report_path.exists():
            webbrowser.open(Path(report_path).resolve().as_uri())
        return rc

    if args.suite == "sequential":
        overall_rc = 0
        generated_reports: List[Path] = []
        total_mods = len(MODULE_FILES)
        for idx, (mod_name, mod_file) in enumerate(MODULE_FILES.items(), start=1):
            print("=" * 72)
            print(f"[Runner] MODULE {idx}/{total_mods}: {mod_name.upper()} ({mod_file})")
            print("=" * 72)
            report_path = REPORTS_DIR / f"report_{mod_name}_{timestamp}.html"
            rc = _run_pytest([mod_file], report_path)
            generated_reports.append(report_path)
            if rc != 0:
                overall_rc = rc
        if args.open_report and generated_reports:
            webbrowser.open(Path(generated_reports[-1]).resolve().as_uri())
        return overall_rc

    report_path = REPORTS_DIR / f"report_{args.suite}_{timestamp}.html"
    marker = None if args.suite == "all" else args.suite
    rc = _run_pytest(["tests"], report_path, marker=marker)
    if args.open_report and report_path.exists():
        webbrowser.open(Path(report_path).resolve().as_uri())
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
