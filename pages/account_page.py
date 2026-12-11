"""Notifications and Account Page Objects for Super Office 12."""

from __future__ import annotations

from pages.base_page import BasePage


class NotificationsPage(BasePage):
    """Represents the Thông báo bottom tab."""

    def open(self) -> "NotificationsPage":
        self.go_to_tab("Thông báo")
        return self

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("Thông báo", timeout=timeout)
            and self.driver.exists_desc("Mở menu", timeout=timeout)
        )


class AccountPage(BasePage):
    """Represents the Tài khoản bottom tab."""

    MENU_ITEMS = (
        "Hồ sơ",
        "Thông báo",
        "Ngành nghề",
        "Trí nhớ cá nhân",
        "Bảo mật",
        "Quyền riêng tư & AI",
    )

    def open(self) -> "AccountPage":
        self.go_to_tab("Tài khoản")
        return self

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_desc("Hồ sơ", timeout=timeout)
            and self.driver.exists_desc("Bảo mật", timeout=timeout)
        )

    def has_menu_item(self, name: str) -> bool:
        return self.driver.exists_desc(name, timeout=3.0)

