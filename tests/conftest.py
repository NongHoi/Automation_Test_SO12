"""Pytest fixtures, HTML report hooks, and auto Google Sheet bug reporting."""

from __future__ import annotations

import base64
import os
from datetime import datetime
from pathlib import Path
from typing import Generator, List

import pytest

from config.settings import APP_PACKAGE, DEVICE_SERIAL, LDPLAYER_INDEX
from core.bug_reporter import (
    BugEntry,
    fetch_existing_sheet_row_count,
    save_bugs_csv,
    write_bugs_to_google_sheet,
)
from core.driver import AndroidDriver
from core.ldplayer import LDPlayerManager
from core.step_logger import StepTracker
from pages import BasePage

_COLLECTED_BUGS: List[BugEntry] = []


@pytest.fixture(scope="session")
def ldplayer() -> LDPlayerManager:
    manager = LDPlayerManager()
    manager.ensure_ready(index=LDPLAYER_INDEX, serial=DEVICE_SERIAL)
    installed = manager.get_installed_packages(serial=DEVICE_SERIAL)
    if APP_PACKAGE not in installed:
        pytest.fail(
            f"App '{APP_PACKAGE}' is not installed on LDPlayer ({DEVICE_SERIAL})."
        )
    return manager


@pytest.fixture(scope="session")
def driver(ldplayer: LDPlayerManager) -> Generator[AndroidDriver, None, None]:
    drv = AndroidDriver().connect()
    drv.start_app(clear_state=False)
    yield drv


@pytest.fixture
def steps(request: pytest.FixtureRequest) -> StepTracker:
    return StepTracker(test_name=request.node.name)


@pytest.fixture(autouse=True)
def ensure_home_before_test(driver: AndroidDriver) -> Generator[None, None, None]:
    """Keep Super Office 12 in foreground and return to Trang chủ before each test."""
    if driver.current_package() != APP_PACKAGE:
        driver.start_app(clear_state=False)
    BasePage(driver).go_home()
    yield


def _infer_feature(test_name: str) -> str:
    lower = test_name.lower()
    for mod in (
        "SuperWriter",
        "SuperSens",
        "SuperSheet",
        "SuperSlide",
        "SuperMail",
        "SuperNote",
        "SuperMeeting",
        "SuperChat",
        "Files",
    ):
        if mod.lower() in lower:
            return mod
    return "Navigation / Home"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo) -> Generator:
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])

    if report.when == "call":
        pytest_html = item.config.pluginmanager.getplugin("html")
        tracker = item.funcargs.get("steps")
        if pytest_html is not None and isinstance(tracker, StepTracker) and tracker.records:
            extras.append(pytest_html.extras.html(tracker.to_html_table()))

        if report.failed:
            screenshot_path = ""
            drv = item.funcargs.get("driver")
            if isinstance(drv, AndroidDriver):
                try:
                    img_path: Path = drv.take_screenshot(f"fail_{item.name}")
                    screenshot_path = str(img_path)
                    if pytest_html is not None and img_path.exists():
                        encoded = base64.b64encode(img_path.read_bytes()).decode("ascii")
                        extras.append(pytest_html.extras.image(encoded, mime_type="image/png"))
                except Exception:
                    pass

            # Record bug for Google Sheet reporting
            failed_step = None
            repro_lines = []
            if isinstance(tracker, StepTracker) and tracker.records:
                for rec in tracker.records:
                    repro_lines.append(f"{rec.index}. {rec.flow} (In: {rec.input_data})")
                    if not rec.passed:
                        failed_step = rec

            bug_num = fetch_existing_sheet_row_count() + len(_COLLECTED_BUGS)
            _COLLECTED_BUGS.append(
                BugEntry(
                    bug_id=f"BUG-{bug_num:03d}",
                    title=(
                        f"[{_infer_feature(item.name)}] {failed_step.flow}"
                        if failed_step
                        else f"[{_infer_feature(item.name)}] {item.name} failed"
                    ),
                    feature=_infer_feature(item.name),
                    steps_repro="\n".join(repro_lines) if repro_lines else item.name,
                    expected=failed_step.expected if failed_step else "Test passed",
                    actual=(
                        failed_step.actual
                        if failed_step
                        else str(report.longreprtext)[:300]
                    ),
                    detected_date=datetime.now().strftime("%Y-%m-%d"),
                    notes=f"Screenshot: {screenshot_path}" if screenshot_path else "",
                )
            )
    report.extras = extras


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if not _COLLECTED_BUGS:
        print("\n[BugReporter] Khong co bug nao duoc phat hien.")
        return

    csv_path = save_bugs_csv(_COLLECTED_BUGS)
    print(f"\n[BugReporter] Da luu {len(_COLLECTED_BUGS)} bug vao CSV: {csv_path}")

    if os.getenv("SKIP_GSHEET", "0") != "1":
        ok = write_bugs_to_google_sheet(_COLLECTED_BUGS, headless=False)
        if ok:
            print("[BugReporter] Da mo Google Sheet va ghi bug thanh cong!")
        else:
            print("[BugReporter] Khong the tu dong ghi vao Google Sheet (xem log/CSV).")
