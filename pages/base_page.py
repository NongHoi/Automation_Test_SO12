"""Base Page Object shared across all Super Office 12 screens."""

from __future__ import annotations

from core.driver import AndroidDriver


class BasePage:
    """Common navigation and assertion helpers."""

    BOTTOM_TABS = ("Trang chủ", "Ứng dụng", "Tệp", "Thông báo", "Tài khoản")

    def __init__(self, driver: AndroidDriver) -> None:
        self.driver = driver

    def go_to_tab(self, tab_name: str) -> None:
        if tab_name not in self.BOTTOM_TABS:
            raise ValueError(f"Unknown bottom tab: {tab_name}")
        clicked = self.driver.click_desc(tab_name)
        if not clicked:
            raise AssertionError(f"Bottom tab '{tab_name}' not found or not clickable.")
        self.driver.sleep(0.8)

    def _is_on_home(self) -> bool:
        return (
            self.driver.exists_desc("SUPERCHAT, Trò chuyện", timeout=1.0)
            and self.driver.exists_desc("Trang chủ", timeout=1.0)
        )

    def go_home(self) -> None:
        """Navigate back to Trang chủ via back button or bottom tab."""
        for _ in range(4):
            if self._is_on_home():
                return
            if self.driver.exists_desc("Trang chủ", timeout=1.0):
                self.driver.click_desc("Trang chủ")
                self.driver.sleep(0.8)
                if self._is_on_home():
                    return
            if self.driver.exists_desc("Quay lại trang chủ", timeout=0.8):
                self.driver.click_desc("Quay lại trang chủ")
                self.driver.sleep(0.8)
            elif self.driver.exists_desc("Đóng", timeout=0.8):
                self.driver.click_desc("Đóng")
                self.driver.sleep(0.8)
            elif self.driver.exists_desc("Quay lại", timeout=1.0):
                self.driver.click_desc("Quay lại")
                self.driver.sleep(0.8)
            else:
                self.driver.press_back()
                self.driver.sleep(0.8)

    def click_back(self) -> None:
        if not self.driver.click_desc("Quay lại", timeout=3.0):
            self.driver.press_back()
        self.driver.sleep(0.8)

