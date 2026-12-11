"""Apps Page Object (Ứng dụng tab) for Super Office 12."""

from __future__ import annotations

from pages.base_page import BasePage


class AppsPage(BasePage):
    """Represents the Ứng dụng bottom tab."""

    CORE_APPS = (
        "SUPERWRITER, Soạn thảo",
        "SUPERSHEET, Bảng tính",
        "SUPERSLIDE, Trình chiếu",
        "SUPERMAIL, Hộp thư",
        "SUPERNOTE, Ghi chú",
        "SUPERMEETING, Cuộc họp",
    )

    def open(self) -> "AppsPage":
        self.go_to_tab("Ứng dụng")
        return self

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("Ứng dụng", timeout=timeout)
            and self.driver.exists_desc("Mở menu", timeout=timeout)
        )

