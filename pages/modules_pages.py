"""Page Objects for Super Office 12 modules (full interactive features)."""

from __future__ import annotations

from pages.base_page import BasePage


class SuperSheetPage(BasePage):
    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperSheet", timeout=timeout)
            and self.driver.exists_desc("Tạo bảng tính mới", timeout=timeout)
        )

    def create_new_sheet(self, timeout: float = 45.0) -> None:
        if not self.driver.click_desc("Tạo bảng tính mới"):
            raise AssertionError("Button 'Tạo bảng tính mới' not found.")
        self.driver.sleep(1.5)
        self.driver.wait_for_loading_gone(timeout=timeout)

    def is_editor_loaded(self, timeout: float = 10.0) -> bool:
        return (
            self.driver.exists_text("A1", timeout=timeout)
            and self.driver.exists_desc("Thêm trang tính", timeout=timeout)
        )

    def enter_formula_bar(self, value: str) -> None:
        formula_box = self.driver.d(text="Nhập giá trị hoặc =công thức")
        if not formula_box.wait(timeout=5.0):
            formula_box = self.driver.d(className="android.widget.EditText")
        if not formula_box.wait(timeout=5.0):
            raise AssertionError("Formula EditText not found in SuperSheet editor.")
        formula_box.click()
        formula_box.set_text(value)
        self.driver.d.press("enter")
        self.driver.sleep(1.0)

    def add_sheet_tab(self, sheet_name: str = "BaoCao_Q4") -> None:
        if not self.driver.click_desc("Thêm trang tính"):
            raise AssertionError("Button 'Thêm trang tính' not found.")
        self.driver.sleep(0.8)
        name_box = self.driver.d(description="Thêm trang tính")
        if name_box.wait(timeout=3.0):
            name_box.click()
            name_box.set_text(sheet_name)
            self.driver.sleep(0.4)
        if not self.driver.click_desc("Lưu"):
            raise AssertionError("Button 'Lưu' not found in Thêm trang tính dialog.")
        self.driver.sleep(1.2)


class SuperSlidePage(BasePage):
    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperSlide", timeout=timeout)
            and self.driver.exists_desc("Tạo slide mới", timeout=timeout)
        )

    def create_new_deck(self, timeout: float = 45.0) -> None:
        if not self.driver.click_desc("Tạo slide mới"):
            raise AssertionError("Button 'Tạo slide mới' not found.")
        self.driver.sleep(1.5)
        self.driver.wait_for_loading_gone(timeout=timeout)

    def is_editor_loaded(self, timeout: float = 10.0) -> bool:
        return (
            self.driver.exists_desc("Trang chiếu mới", timeout=timeout)
            and self.driver.exists_text("1 / 1", timeout=timeout)
        )

    def add_new_slide(self, layout_desc: str = "Bố trí Title and Content") -> None:
        if not self.driver.click_desc("Trang chiếu mới"):
            raise AssertionError("Button 'Trang chiếu mới' not found.")
        self.driver.sleep(1.0)
        if self.driver.exists_desc(layout_desc, timeout=4.0):
            self.driver.click_desc(layout_desc)
            self.driver.sleep(1.5)


class SuperMailPage(BasePage):
    FILTERS = ("Chưa đọc", "Đính kèm", "Đề cập", "Tất cả")

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_desc("Tìm trong thư", timeout=timeout)
            and self.driver.exists_desc("Tất cả", timeout=timeout)
        )

    def select_filter(self, name: str) -> None:
        if not self.driver.click_desc(name):
            raise AssertionError(f"SuperMail filter '{name}' not found.")
        self.driver.sleep(0.8)

    def search(self, query: str) -> None:
        if not self.driver.set_text_by_desc("Tìm trong thư", query):
            raise AssertionError("Search box 'Tìm trong thư' not found.")
        self.driver.sleep(1.0)

    def clear_search(self) -> None:
        el = self.driver.d(description="Tìm trong thư")
        if el.wait(timeout=3.0):
            el.clear_text()
            self.driver.sleep(0.6)

    def open_compose(self) -> None:
        if not self.driver.click_desc("Soạn thư"):
            raise AssertionError("Button 'Soạn thư' not found in SuperMail.")
        self.driver.sleep(1.5)

    def compose_and_send_email(self, to_addr: str, subject: str, body: str) -> None:
        self.open_compose()
        to_box = self.driver.d(description="Đến")
        if not to_box.wait(timeout=5.0):
            raise AssertionError("Recipient input 'Đến' not found.")
        to_box.click()
        to_box.set_text(to_addr)
        self.driver.d.press("enter")
        self.driver.sleep(0.5)

        subj_box = self.driver.d(description="Tiêu đề")
        if not subj_box.wait(timeout=5.0):
            raise AssertionError("Subject input 'Tiêu đề' not found.")
        subj_box.click()
        subj_box.set_text(subject)
        self.driver.sleep(0.4)

        body_box = self.driver.d(text="Soạn nội dung thư")
        if not body_box.wait(timeout=5.0):
            raise AssertionError("Body input 'Soạn nội dung thư' not found.")
        body_box.click()
        body_box.set_text(body)
        self.driver.sleep(0.5)

        if not self.driver.click_desc("Gửi thư"):
            raise AssertionError("Button 'Gửi thư' not found.")
        self.driver.sleep(2.5)


class SuperNotePage(BasePage):
    TABS = ("Gắn sao", "Gần đây", "Thùng rác", "Tất cả")

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperNote", timeout=timeout)
            and self.driver.exists_desc("Ghi chú mới", timeout=timeout)
        )

    def select_tab(self, name: str) -> None:
        if not self.driver.click_desc(name):
            raise AssertionError(f"SuperNote tab '{name}' not found.")
        self.driver.sleep(0.8)

    def click_new_note(self) -> None:
        if not self.driver.click_desc("Ghi chú mới"):
            raise AssertionError("Button 'Ghi chú mới' not found.")
        self.driver.sleep(1.5)


class SuperMeetingPage(BasePage):
    FILTERS = ("Đang họp", "Đã lên lịch", "Tất cả")

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperMeeting", timeout=timeout)
            and self.driver.exists_desc("Tìm cuộc họp", timeout=timeout)
        )

    def switch_view(self, view_name: str) -> None:
        if not self.driver.click_desc(view_name):
            raise AssertionError(f"SuperMeeting view '{view_name}' not found.")
        self.driver.sleep(0.8)

    def select_filter(self, name: str) -> None:
        if not self.driver.click_desc(name):
            raise AssertionError(f"SuperMeeting filter '{name}' not found.")
        self.driver.sleep(0.8)

    def search(self, query: str) -> None:
        if not self.driver.set_text_by_desc("Tìm cuộc họp", query):
            raise AssertionError("Search box 'Tìm cuộc họp' not found.")
        self.driver.sleep(1.0)

    def clear_search(self) -> None:
        el = self.driver.d(description="Tìm cuộc họp")
        if el.wait(timeout=3.0):
            el.clear_text()
            self.driver.sleep(0.6)


class SuperArtPage(BasePage):
    TABS = ("Ảnh AI", "Video AI", "Tổng quan")

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperArt", timeout=timeout)
            and self.driver.exists_desc("Ảnh AI", timeout=timeout)
        )

    def select_tab(self, name: str) -> None:
        if not self.driver.click_desc(name):
            raise AssertionError(f"SuperArt tab '{name}' not found.")
        self.driver.sleep(0.8)

    def click_back(self) -> None:
        if not self.driver.click_desc("Quay lại trang chủ", timeout=3.0):
            super().click_back()
        self.driver.sleep(0.8)


class SuperChatPage(BasePage):
    FILTERS = ("Chưa đọc", "@Nhắc tôi", "Nhóm", "Tất cả")

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperChat", timeout=timeout)
            and self.driver.exists_desc("Tìm cuộc trò chuyện", timeout=timeout)
        )

    def select_filter(self, name: str) -> None:
        if not self.driver.click_desc(name):
            raise AssertionError(f"SuperChat filter '{name}' not found.")
        self.driver.sleep(0.8)

    def search(self, query: str) -> None:
        if not self.driver.set_text_by_desc("Tìm cuộc trò chuyện", query):
            raise AssertionError("Search box 'Tìm cuộc trò chuyện' not found.")
        self.driver.sleep(1.0)

    def clear_search(self) -> None:
        el = self.driver.d(description="Tìm cuộc trò chuyện")
        if el.wait(timeout=3.0):
            el.clear_text()
            self.driver.sleep(0.6)
