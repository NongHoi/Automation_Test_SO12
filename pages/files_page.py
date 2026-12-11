"""Files Page Object (Tệp tab) for Super Office 12."""

from __future__ import annotations

from pages.base_page import BasePage


class FilesPage(BasePage):
    """Represents the Tệp bottom tab with sub-tabs, filters, and search."""

    SUB_TABS = ("Gần đây", "Yêu thích", "Thư mục", "Được chia sẻ")

    def open(self) -> "FilesPage":
        self.go_to_tab("Tệp")
        return self

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_desc("Tìm tệp", timeout=timeout)
            and self.driver.exists_desc("Gần đây", timeout=timeout)
        )

    def select_sub_tab(self, name: str) -> None:
        if name not in self.SUB_TABS:
            raise ValueError(f"Unknown Files sub-tab: {name}")
        if not self.driver.click_desc(name):
            raise AssertionError(f"Sub-tab '{name}' not found.")
        self.driver.sleep(0.8)

    def search(self, query: str) -> None:
        if not self.driver.set_text_by_desc("Tìm tệp", query):
            raise AssertionError("Search input 'Tìm tệp' not found.")
        self.driver.sleep(1.0)

    def clear_search(self) -> None:
        el = self.driver.d(description="Tìm tệp")
        if el.wait(timeout=3.0):
            el.clear_text()
            self.driver.sleep(0.8)

