"""Home Page Object (Trang chủ) for Super Office 12."""

from __future__ import annotations

from typing import Dict

from pages.base_page import BasePage


class HomePage(BasePage):
    """Represents the main Trang chủ screen with 9 mini-apps and recent documents."""

    MINI_APPS: Dict[str, str] = {
        "SuperWriter": "SUPERWRITER, Soạn thảo",
        "SuperSheet": "SUPERSHEET, Bảng tính",
        "SuperSlide": "SUPERSLIDE, Trình chiếu",
        "SuperMail": "SUPERMAIL, Hộp thư",
        "SuperNote": "SUPERNOTE, Ghi chú",
        "SuperMeeting": "SUPERMEETING, Cuộc họp",
        "SuperArt": "SUPERART, Tạo ảnh AI",
        "SuperSens": "SUPERSENS, Trợ lý AI",
        "SuperChat": "SUPERCHAT, Trò chuyện",
    }

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_desc("SUPERCHAT, Trò chuyện", timeout=timeout)
            and self.driver.exists_desc("Trang chủ", timeout=timeout)
        )

    def has_mini_app(self, app_name: str) -> bool:
        desc = self.MINI_APPS.get(app_name)
        if not desc:
            raise ValueError(f"Unknown mini-app: {app_name}")
        return self.driver.exists_desc(desc, timeout=3.0)

    def open_mini_app(self, app_name: str) -> None:
        desc = self.MINI_APPS.get(app_name)
        if not desc:
            raise ValueError(f"Unknown mini-app: {app_name}")
        if not self.driver.click_desc(desc):
            raise AssertionError(f"Could not click mini-app '{app_name}' ({desc}).")
        self.driver.sleep(1.2)

    def open_all_recent_documents(self) -> None:
        if not self.driver.click_desc("Xem tất cả"):
            raise AssertionError("Button 'Xem tất cả' not found on Home screen.")
        self.driver.sleep(1.0)

