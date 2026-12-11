"""Module test suite: SuperSens Trợ lý AI (30+ test cases)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperSensPage


def _open_sens(driver: AndroidDriver) -> SuperSensPage:
    HomePage(driver).open_mini_app("SuperSens")
    return SuperSensPage(driver)


@pytest.mark.supersens
def test_ss_01_open_module(driver: AndroidDriver, steps: StepTracker) -> None:
    sens = _open_sens(driver)
    ok = sens.is_loaded()
    steps.verify("Mở SuperSens", "Tap SUPERSENS", "Hiển thị SuperSens", str(ok), ok)


@pytest.mark.supersens
@pytest.mark.parametrize(
    "desc_label",
    [
        "Quay lại",
        "Lịch sử trò chuyện",
        "Hội thoại mới",
        "Phân tích báo cáo",
        "Tạo slide thuyết trình",
        "Lên kế hoạch marketing",
        "Tóm tắt cuộc họp",
        "Viết email phản hồi",
        "Chế độ Tìm kiếm AI chuyên sâu",
        "Đính kèm",
        "Hỏi SuperSens",
        "Nhập bằng giọng nói",
        "Gửi",
    ],
)
def test_ss_02_to_14_ui_controls_visible(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_sens(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(
        f"Kiểm tra thành phần '{desc_label}'",
        desc_label,
        f"Hiển thị '{desc_label}'",
        "Hiển thị" if ok else "Không thấy",
        ok,
    )


@pytest.mark.supersens
@pytest.mark.parametrize("text_label", ["SuperSens", "Hôm nay bạn muốn làm gì?", "Tìm kiếm AI"])
def test_ss_15_to_17_labels_visible(
    driver: AndroidDriver, steps: StepTracker, text_label: str
) -> None:
    _open_sens(driver)
    ok = driver.exists_text(text_label, timeout=4.0)
    steps.verify(f"Kiểm tra nhãn '{text_label}'", text_label, "Hiển thị", str(ok), ok)


@pytest.mark.supersens
def test_ss_18_toggle_deep_search_switch(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_sens(driver)
    clicked = driver.click_desc("Chế độ Tìm kiếm AI chuyên sâu")
    driver.sleep(0.5)
    clicked_back = driver.click_desc("Chế độ Tìm kiếm AI chuyên sâu")
    steps.verify("Bật/Tắt Tìm kiếm AI chuyên sâu", "Tap switch 2 lần", "Switch hoạt động", str(clicked and clicked_back), clicked and clicked_back)


@pytest.mark.supersens
def test_ss_19_open_and_close_history(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_sens(driver)
    clicked = driver.click_desc("Lịch sử trò chuyện")
    driver.sleep(1.0)
    driver.press_back()
    steps.verify("Mở Lịch sử trò chuyện", "Tap Lịch sử", "Mở danh sách lịch sử", str(clicked), clicked)


@pytest.mark.supersens
def test_ss_20_new_conversation_button(driver: AndroidDriver, steps: StepTracker) -> None:
    sens = _open_sens(driver)
    sens.start_new_conversation()
    ok = sens.is_loaded()
    steps.verify("Tạo hội thoại mới", "Tap Hội thoại mới", "Reset hội thoại thành công", str(ok), ok)


@pytest.mark.supersens
@pytest.mark.parametrize(
    "prompt",
    [
        "Chào bạn, hãy giới thiệu ngắn về bạn trong 1 câu.",
        "Viết 2 câu chúc buổi sáng tích cực.",
        "Liệt kê 3 mẹo làm việc hiệu quả.",
        "Tóm tắt lợi ích của AI trong văn phòng trong 2 câu.",
        "Viết tiêu đề email xin nghỉ phép ngắn gọn.",
    ],
)
def test_ss_21_to_25_ai_prompts_and_verify(
    driver: AndroidDriver, steps: StepTracker, prompt: str
) -> None:
    sens = _open_sens(driver)
    sens.start_new_conversation()
    responses = sens.ask_ai_and_wait(prompt, timeout=60.0)
    combined = " | ".join(responses).strip()
    ok = len(combined) > 10
    steps.verify(
        "Gửi prompt & đợi SuperSens trả lời",
        prompt,
        "Nhận câu trả lời hợp lệ (>10 ký tự)",
        f"({len(combined)} ký tự): {combined[:120]}",
        ok,
    )


@pytest.mark.supersens
@pytest.mark.parametrize(
    "quick_btn",
    [
        "Phân tích báo cáo",
        "Tạo slide thuyết trình",
        "Lên kế hoạch marketing",
        "Tóm tắt cuộc họp",
        "Viết email phản hồi",
    ],
)
def test_ss_26_to_30_quick_suggestion_buttons(
    driver: AndroidDriver, steps: StepTracker, quick_btn: str
) -> None:
    _open_sens(driver)
    clicked = driver.click_desc(quick_btn)
    driver.sleep(1.0)
    steps.verify(
        f"Chọn gợi ý nhanh '{quick_btn}'",
        quick_btn,
        "Điền/kích hoạt gợi ý nhanh không lỗi",
        "Thành công" if clicked else "Thất bại",
        clicked,
    )

