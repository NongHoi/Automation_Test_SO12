"""SuperSens Page Object (Trợ lý AI) for Super Office 12."""

from __future__ import annotations

from pages.base_page import BasePage


class SuperSensPage(BasePage):
    """Represents the SuperSens AI Assistant module."""

    def is_loaded(self, timeout: float = 5.0) -> bool:
        return (
            self.driver.exists_text("SuperSens", timeout=timeout)
            and self.driver.exists_desc("Hỏi SuperSens", timeout=timeout)
        )

    def start_new_conversation(self) -> None:
        if self.driver.exists_desc("Hội thoại mới", timeout=2.0):
            self.driver.click_desc("Hội thoại mới")
            self.driver.sleep(1.0)

    def ask_ai_and_wait(self, prompt: str, timeout: float = 60.0) -> list[str]:
        """Type a prompt into 'Hỏi SuperSens', tap 'Gửi', wait for AI to finish, and return response texts."""
        baseline = self.driver.extract_visible_texts()
        if not self.driver.set_text_by_desc("Hỏi SuperSens", prompt):
            raise AssertionError("Input 'Hỏi SuperSens' not found.")
        self.driver.sleep(0.5)
        if not self.driver.click_desc("Gửi"):
            raise AssertionError("Button 'Gửi' not found in SuperSens.")

        return self.driver.wait_for_ai_response(
            baseline_texts=baseline,
            prompt_text=prompt,
            timeout=timeout,
        )

