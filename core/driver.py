"""UIAutomator2 driver wrapper for Android automation."""

from __future__ import annotations

import logging
from pathlib import Path
from typing import Optional

import uiautomator2 as u2

from config.settings import (
    APP_ACTIVITY,
    APP_LAUNCH_TIMEOUT,
    APP_PACKAGE,
    DEFAULT_TIMEOUT,
    DEVICE_SERIAL,
    SCREENSHOTS_DIR,
)

logger = logging.getLogger("superoffice.driver")


class AndroidDriver:
    """High-level wrapper around uiautomator2.Device for Super Office 12."""

    def __init__(
        self,
        serial: str = DEVICE_SERIAL,
        package: str = APP_PACKAGE,
        activity: str = APP_ACTIVITY,
        timeout: float = DEFAULT_TIMEOUT,
    ) -> None:
        self.serial = serial
        self.package = package
        self.activity = activity
        self.timeout = timeout
        self._device: Optional[u2.Device] = None

    @property
    def d(self) -> u2.Device:
        if self._device is None:
            raise RuntimeError("Driver not connected. Call connect() first.")
        return self._device

    def connect(self) -> "AndroidDriver":
        logger.info("Connecting uiautomator2 to %s", self.serial)
        self._device = u2.connect(self.serial)
        self._device.implicitly_wait(self.timeout)
        return self

    def start_app(self, clear_state: bool = False) -> None:
        logger.info("Starting %s (clear_state=%s)", self.package, clear_state)
        self.d.app_start(self.package, activity=self.activity, stop=clear_state)
        self.d.app_wait(self.package, timeout=APP_LAUNCH_TIMEOUT, front=True)

    def stop_app(self) -> None:
        logger.info("Stopping %s", self.package)
        self.d.app_stop(self.package)

    def current_package(self) -> str:
        return self.d.app_current().get("package", "")

    def press_back(self) -> None:
        self.d.press("back")

    def sleep(self, seconds: float) -> None:
        self.d.sleep(seconds)

    def click_desc(self, desc: str, timeout: Optional[float] = None) -> bool:
        wait_time = self.timeout if timeout is None else timeout
        el = self.d(description=desc)
        if el.wait(timeout=wait_time):
            el.click()
            return True
        return False

    def click_desc_contains(self, partial_desc: str, timeout: Optional[float] = None) -> bool:
        wait_time = self.timeout if timeout is None else timeout
        el = self.d(descriptionContains=partial_desc)
        if el.wait(timeout=wait_time):
            el.click()
            return True
        return False

    def click_text(self, text: str, timeout: Optional[float] = None) -> bool:
        wait_time = self.timeout if timeout is None else timeout
        el = self.d(text=text)
        if el.wait(timeout=wait_time):
            el.click()
            return True
        return False

    def exists_desc(self, desc: str, timeout: float = 3.0) -> bool:
        return bool(self.d(description=desc).wait(timeout=timeout))

    def exists_desc_contains(self, partial_desc: str, timeout: float = 3.0) -> bool:
        return bool(self.d(descriptionContains=partial_desc).wait(timeout=timeout))

    def exists_text(self, text: str, timeout: float = 3.0) -> bool:
        return bool(self.d(text=text).wait(timeout=timeout))

    def exists_text_contains(self, partial_text: str, timeout: float = 3.0) -> bool:
        return bool(self.d(textContains=partial_text).wait(timeout=timeout))

    def set_text_by_desc(self, desc: str, value: str, timeout: Optional[float] = None) -> bool:
        wait_time = self.timeout if timeout is None else timeout
        el = self.d(description=desc)
        if el.wait(timeout=wait_time):
            el.click()
            el.set_text(value)
            return True
        return False

    def take_screenshot(self, name: str) -> Path:
        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        safe_name = "".join(c if c.isalnum() or c in ("-", "_") else "_" for c in name)
        path = SCREENSHOTS_DIR / f"{safe_name}.png"
        self.d.screenshot(str(path))
        return path

    def dump_hierarchy(self) -> str:
        return self.d.dump_hierarchy()

    def extract_visible_texts(self) -> list[str]:
        """Return all non-empty TextView/View text strings currently on screen."""
        import xml.etree.ElementTree as ET

        root = ET.fromstring(self.dump_hierarchy())
        texts: list[str] = []
        for node in root.iter("node"):
            t = (node.attrib.get("text") or "").strip()
            if t:
                texts.append(t)
        return texts

    def extract_texts_in_y_range(
        self,
        y_min: int,
        y_max: int,
        exclude: tuple[str, ...] = (),
    ) -> list[str]:
        """Return visible texts whose bounding box lies within [y_min, y_max]."""
        import re
        import xml.etree.ElementTree as ET

        root = ET.fromstring(self.dump_hierarchy())
        texts: list[str] = []
        for node in root.iter("node"):
            t = (node.attrib.get("text") or "").strip()
            if not t or t in exclude:
                continue
            bounds = node.attrib.get("bounds", "")
            m = re.match(r"\[(\d+),(\d+)\]\[(\d+),(\d+)\]", bounds)
            if m:
                y1, y2 = int(m.group(2)), int(m.group(4))
                if y1 >= y_min and y2 <= y_max:
                    texts.append(t)
        return texts

    @staticmethod
    def compare_region_pixels(
        before_path: Path,
        after_path: Path,
        crop_box: tuple[int, int, int, int],
    ) -> tuple[int, int, float]:
        """Compare pixel diff & non-white pixels in crop_box. Returns (diff_px, non_white_px, diff_pct)."""
        from PIL import Image, ImageChops

        img1 = Image.open(before_path).crop(crop_box).convert("RGB")
        img2 = Image.open(after_path).crop(crop_box).convert("RGB")
        diff = ImageChops.difference(img1, img2)
        total = img1.width * img1.height
        diff_data = diff.get_flattened_data() if hasattr(diff, "get_flattened_data") else diff.getdata()
        img2_data = img2.get_flattened_data() if hasattr(img2, "get_flattened_data") else img2.getdata()
        diff_px = sum(1 for px in diff_data if sum(px) > 30)
        non_white_px = sum(1 for r, g, b in img2_data if r < 240 or g < 240 or b < 240)
        diff_pct = (diff_px / total * 100.0) if total else 0.0
        return diff_px, non_white_px, diff_pct

    def wait_for_loading_gone(
        self,
        loading_keywords: tuple[str, ...] = (
            "Đang đọc nội dung",
            "Đang tải",
            "Đang tạo",
            "Đang xử lý",
            "Đang suy nghĩ",
            "Đang viết",
        ),
        timeout: float = 45.0,
        poll_interval: float = 1.5,
    ) -> bool:
        """Wait until none of the loading_keywords appear on screen."""
        import time

        deadline = time.time() + timeout
        while time.time() < deadline:
            texts = " | ".join(self.extract_visible_texts())
            if not any(kw.lower() in texts.lower() for kw in loading_keywords):
                return True
            self.sleep(poll_interval)
        return False

    def wait_for_ai_response(
        self,
        baseline_texts: list[str],
        prompt_text: str = "",
        timeout: float = 60.0,
        poll_interval: float = 2.0,
        stable_rounds: int = 2,
    ) -> list[str]:
        """Wait for AI generation to finish and return newly appeared text blocks."""
        import time

        self.sleep(2.0)
        baseline_set = set(baseline_texts)
        if prompt_text:
            baseline_set.add(prompt_text.strip())

        deadline = time.time() + timeout
        last_new: list[str] = []
        unchanged_count = 0

        loading_markers = (
            "đang tạo",
            "đang suy nghĩ",
            "đang xử lý",
            "đang viết",
            "đang trả lời",
            "dừng tạo",
            "generating",
        )

        while time.time() < deadline:
            current_texts = self.extract_visible_texts()
            joined_lower = " | ".join(current_texts).lower()
            is_loading = any(m in joined_lower for m in loading_markers)

            new_texts = [
                t for t in current_texts
                if t not in baseline_set and len(t) > 1
            ]

            if not is_loading and new_texts:
                if new_texts == last_new:
                    unchanged_count += 1
                    if unchanged_count >= stable_rounds:
                        return new_texts
                else:
                    unchanged_count = 0
                    last_new = new_texts
            else:
                unchanged_count = 0
                if new_texts:
                    last_new = new_texts

            self.sleep(poll_interval)

        if last_new:
            return last_new
        raise TimeoutError(f"AI did not finish generating a response within {timeout}s.")

