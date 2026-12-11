"""Structured step-by-step verification logger for detailed HTML test reports."""

from __future__ import annotations

import html
import logging
from dataclasses import dataclass, field
from typing import List

logger = logging.getLogger("superoffice.steps")


@dataclass
class StepRecord:
    index: int
    flow: str
    input_data: str
    expected: str
    actual: str
    passed: bool


@dataclass
class StepTracker:
    """Tracks each processing step, expected output, actual screen result, and verification."""

    test_name: str
    records: List[StepRecord] = field(default_factory=list)

    def verify(
        self,
        flow: str,
        input_data: str,
        expected: str,
        actual: str,
        condition: bool,
    ) -> None:
        idx = len(self.records) + 1
        rec = StepRecord(
            index=idx,
            flow=flow,
            input_data=input_data,
            expected=expected,
            actual=actual,
            passed=bool(condition),
        )
        self.records.append(rec)
        status = "PASS" if rec.passed else "FAIL"
        logger.info(
            "[%s] Step %d (%s) | In=%s | Expected=%s | Actual=%s",
            status,
            idx,
            flow,
            input_data,
            expected,
            actual,
        )
        if not rec.passed:
            raise AssertionError(
                f"Step {idx} [{flow}] FAILED.\n"
                f"  Input   : {input_data}\n"
                f"  Expected: {expected}\n"
                f"  Actual  : {actual}"
            )

    def to_html_table(self) -> str:
        if not self.records:
            return ""
        rows = []
        for r in self.records:
            badge_color = "#16a34a" if r.passed else "#dc2626"
            badge_text = "PASS" if r.passed else "FAIL"
            rows.append(
                "<tr>"
                f"<td style='padding:6px;border:1px solid #ddd;text-align:center'>{r.index}</td>"
                f"<td style='padding:6px;border:1px solid #ddd'>{html.escape(r.flow)}</td>"
                f"<td style='padding:6px;border:1px solid #ddd'>{html.escape(r.input_data)}</td>"
                f"<td style='padding:6px;border:1px solid #ddd'>{html.escape(r.expected)}</td>"
                f"<td style='padding:6px;border:1px solid #ddd'>{html.escape(r.actual)}</td>"
                f"<td style='padding:6px;border:1px solid #ddd;text-align:center;"
                f"font-weight:bold;color:#fff;background:{badge_color}'>{badge_text}</td>"
                "</tr>"
            )
        return (
            "<table style='border-collapse:collapse;width:100%;font-size:13px;margin:8px 0'>"
            "<thead><tr style='background:#f1f5f9'>"
            "<th style='padding:6px;border:1px solid #ddd'>#</th>"
            "<th style='padding:6px;border:1px solid #ddd'>Luồng xử lý</th>"
            "<th style='padding:6px;border:1px solid #ddd'>Đầu vào</th>"
            "<th style='padding:6px;border:1px solid #ddd'>Kết quả mong đợi</th>"
            "<th style='padding:6px;border:1px solid #ddd'>Kết quả thực tế trên màn hình</th>"
            "<th style='padding:6px;border:1px solid #ddd'>Trạng thái</th>"
            "</tr></thead>"
            f"<tbody>{''.join(rows)}</tbody></table>"
        )

