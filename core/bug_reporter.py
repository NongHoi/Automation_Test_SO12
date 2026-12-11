"""Automatic bug reporter: saves local CSV and appends failed tests to Google Sheet."""

from __future__ import annotations

import csv
import io
import logging
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import List

import requests

from config.settings import GOOGLE_SHEET_CSV_URL, GOOGLE_SHEET_URL, REPORTS_DIR

logger = logging.getLogger("superoffice.bug_reporter")


@dataclass
class BugEntry:
    bug_id: str
    title: str
    feature: str
    steps_repro: str
    expected: str
    actual: str
    severity: str = "High"
    priority: str = "P1"
    status: str = "Open"
    environment: str = "Adr"
    reporter: str = "Nông Hội"
    assignee: str = ""
    detected_date: str = ""
    notes: str = ""

    def to_row(self) -> List[str]:
        return [
            self.bug_id,
            self.title,
            self.feature,
            self.steps_repro,
            self.expected,
            self.actual,
            self.severity,
            self.priority,
            self.status,
            self.environment,
            self.reporter,
            self.assignee,
            self.detected_date,
            self.notes,
        ]


def fetch_existing_sheet_row_count() -> int:
    """Fetch current row count (including header) from public CSV export."""
    try:
        resp = requests.get(GOOGLE_SHEET_CSV_URL, timeout=10)
        if resp.status_code == 200:
            rows = list(csv.reader(io.StringIO(resp.text)))
            non_empty = [r for r in rows if any(cell.strip() for cell in r)]
            return max(1, len(non_empty))
    except Exception as exc:
        logger.warning("Could not fetch Google Sheet CSV: %s", exc)
    return 1


def save_bugs_csv(bugs: List[BugEntry]) -> Path:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv_path = REPORTS_DIR / f"bugs_{ts}.csv"
    headers = [
        "Mã Bug",
        "Tiêu đề lỗi",
        "Tính năng",
        "Mô tả & Các bước tái hiện",
        "Kết quả mong đợi",
        "Kết quả thực tế",
        "Mức độ",
        "Độ ưu tiên",
        "Trạng thái",
        "Môi trường",
        "Người báo cáo",
        "Người phụ trách",
        "Ngày phát hiện",
        "Ghi chú",
    ]
    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for b in bugs:
            writer.writerow(b.to_row())
    return csv_path


def write_bugs_to_google_sheet(bugs: List[BugEntry], headless: bool = False) -> bool:
    """Open the Google Sheet in Playwright Chromium and append each bug row."""
    if not bugs:
        return True

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        logger.error("Playwright is not installed; cannot write to Google Sheet.")
        return False

    start_row = fetch_existing_sheet_row_count() + 1
    logger.info("Writing %d bug(s) to Google Sheet starting at row %d", len(bugs), start_row)

    try:
        with sync_playwright() as p:
            try:
                browser = p.chromium.launch(channel="chrome", headless=headless)
            except Exception:
                browser = p.chromium.launch(headless=headless)
            page = browser.new_page(viewport={"width": 1440, "height": 900})
            page.goto(GOOGLE_SHEET_URL, timeout=30000)
            page.wait_for_timeout(4000)

            name_box = page.locator("#t-name-box")
            if name_box.count() == 0:
                logger.error("Google Sheets Name Box (#t-name-box) not found (sheet may require login).")
                browser.close()
                return False

            for idx, bug in enumerate(bugs):
                row_num = start_row + idx
                name_box.click()
                name_box.fill(f"B{row_num}")
                page.keyboard.press("Enter")
                page.wait_for_timeout(400)

                for col_val in bug.to_row():
                    clean_val = col_val.replace("\n", " | ").strip()
                    page.keyboard.type(clean_val, delay=5)
                    page.keyboard.press("Tab")
                    page.wait_for_timeout(120)

                page.keyboard.press("Enter")
                page.wait_for_timeout(600)

            # Wait for Google Sheets auto-save
            page.wait_for_timeout(2500)
            browser.close()
        return True
    except Exception as exc:
        logger.error("Failed to write bugs to Google Sheet: %s", exc)
        return False

