"""SuperWriter Page Object (Soạn thảo) for Super Office 12."""

from __future__ import annotations

from typing import Tuple

from pages.base_page import BasePage


class SuperWriterPage(BasePage):
    """Represents the SuperWriter module and document editor."""

    DOC_CANVAS_CROP = (100, 360, 980, 780)
    DOC_TOOLBAR_TEXTS = ("43%", "100%", "50%", "75%")

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperWriter", timeout=timeout)
            and self.driver.exists_desc("Quay lại", timeout=timeout)
        )

    def has_create_new_button(self) -> bool:
        return self.driver.exists_desc("Tạo tài liệu mới", timeout=3.0)

    def has_open_local_button(self) -> bool:
        return self.driver.exists_desc("Mở từ máy", timeout=3.0)

    def create_new_document(self, timeout: float = 45.0) -> None:
        if not self.driver.click_desc("Tạo tài liệu mới"):
            raise AssertionError("Button 'Tạo tài liệu mới' not found.")
        self.driver.sleep(1.5)
        if not self.driver.wait_for_loading_gone(timeout=timeout):
            raise TimeoutError("SuperWriter document editor did not finish loading.")

    def is_editor_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_desc("Định dạng", timeout=timeout)
            and self.driver.exists_desc("Gửi", timeout=timeout)
        )

    def get_document_canvas_texts(self) -> list[str]:
        """Extract text rendered inside the document page area (y=250..830), excluding chat panel."""
        return self.driver.extract_texts_in_y_range(
            y_min=250,
            y_max=830,
            exclude=self.DOC_TOOLBAR_TEXTS,
        )

    def ask_ai_to_write_and_verify_canvas(
        self,
        command: str,
        timeout: float = 60.0,
    ) -> Tuple[list[str], list[str], int, int, float]:
        """
        Send an AI writing command, wait for AI completion, then verify BOTH:
        1) Chat panel output
        2) Actual document canvas text + pixel change (catches blank white page bug).
        Returns (chat_outputs, doc_texts, diff_px, non_white_px, diff_pct).
        """
        before_img = self.driver.take_screenshot("sw_before_ai")
        baseline = self.driver.extract_visible_texts()

        cmd_box = self.driver.d(text="Nói hoặc gõ lệnh...")
        if not cmd_box.wait(timeout=5.0):
            cmd_box = self.driver.d(className="android.widget.EditText")
        if not cmd_box.wait(timeout=5.0):
            raise AssertionError("AI command EditText not found in SuperWriter editor.")

        cmd_box.click()
        cmd_box.set_text(command)
        self.driver.sleep(0.5)

        if not self.driver.click_desc("Gửi"):
            raise AssertionError("Button 'Gửi' not found in SuperWriter editor.")

        chat_outputs = self.driver.wait_for_ai_response(
            baseline_texts=baseline,
            prompt_text=command,
            timeout=timeout,
        )
        self.driver.sleep(1.5)

        after_img = self.driver.take_screenshot("sw_after_ai")
        doc_texts = self.get_document_canvas_texts()
        diff_px, non_white_px, diff_pct = self.driver.compare_region_pixels(
            before_img,
            after_img,
            self.DOC_CANVAS_CROP,
        )
        return chat_outputs, doc_texts, diff_px, non_white_px, diff_pct
