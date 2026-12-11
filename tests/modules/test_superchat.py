"""Module test suite: SuperChat Trò chuyện (30+ test cases)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperChatPage


def _open_chat(driver: AndroidDriver) -> SuperChatPage:
    HomePage(driver).open_mini_app("SuperChat")
    return SuperChatPage(driver)


@pytest.mark.superchat
def test_ch_01_open_module(driver: AndroidDriver, steps: StepTracker) -> None:
    chat = _open_chat(driver)
    ok = chat.is_loaded()
    steps.verify("Mở SuperChat", "Tap SUPERCHAT", "Hiển thị SuperChat", str(ok), ok)


@pytest.mark.superchat
@pytest.mark.parametrize(
    "desc_label",
    [
        "Quay lại",
        "Tạo mới",
        "Tìm cuộc trò chuyện",
        "Tất cả",
        "Chưa đọc",
        "@Nhắc tôi",
        "Nhóm",
    ],
)
def test_ch_02_to_08_ui_controls_visible(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_chat(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(f"Kiểm tra '{desc_label}'", desc_label, "Hiển thị", str(ok), ok)


@pytest.mark.superchat
@pytest.mark.parametrize(
    "flt",
    ["Chưa đọc", "@Nhắc tôi", "Nhóm", "Tất cả", "Chưa đọc", "Nhóm", "Tất cả"],
)
def test_ch_09_to_15_filter_tabs(
    driver: AndroidDriver, steps: StepTracker, flt: str
) -> None:
    chat = _open_chat(driver)
    chat.select_filter(flt)
    ok = driver.exists_desc(flt, timeout=3.0)
    steps.verify(f"Chọn bộ lọc '{flt}'", flt, "Lọc không lỗi", str(ok), ok)


@pytest.mark.superchat
@pytest.mark.parametrize(
    "query",
    ["Nguyễn", "Ninh", "Hải", "nhóm", "test", "xyz_no_chat_999"],
)
def test_ch_16_to_21_search_conversations(
    driver: AndroidDriver, steps: StepTracker, query: str
) -> None:
    chat = _open_chat(driver)
    chat.search(query)
    if query in ("Nguyễn", "Ninh"):
        ok = driver.exists_text_contains(query, timeout=4.0) or driver.exists_desc_contains(query, timeout=3.0)
    else:
        ok = chat.is_loaded(timeout=3.0)
    chat.clear_search()
    steps.verify(f"Tìm kiếm cuộc trò chuyện '{query}'", query, "Kết quả khớp mong đợi", str(ok), ok)


@pytest.mark.superchat
@pytest.mark.parametrize("flt", ["Chưa đọc", "@Nhắc tôi", "Nhóm", "Tất cả"])
def test_ch_22_to_25_search_then_filter(
    driver: AndroidDriver, steps: StepTracker, flt: str
) -> None:
    chat = _open_chat(driver)
    chat.search("Nguyễn")
    chat.select_filter(flt)
    chat.clear_search()
    ok = chat.is_loaded(timeout=3.0)
    steps.verify(f"Tìm kiếm + lọc '{flt}'", f"Nguyễn + {flt}", "Hoạt động ổn định", str(ok), ok)


@pytest.mark.superchat
def test_ch_26_tap_create_new_chat(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_chat(driver)
    clicked = driver.click_desc("Tạo mới")
    driver.sleep(1.0)
    driver.press_back()
    steps.verify("Mở Tạo cuộc trò chuyện mới", "Tap Tạo mới", "Mở màn hình tạo mới", str(clicked), clicked)


@pytest.mark.superchat
def test_ch_27_open_existing_conversation_and_verify(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_chat(driver)
    opened = driver.click_desc_contains("Nguyễn Hải Ninh", timeout=4.0)
    driver.sleep(1.2)
    has_back = driver.exists_desc("Quay lại", timeout=3.0)
    steps.verify("Mở cuộc trò chuyện Nguyễn Hải Ninh", "Tap Nguyễn Hải Ninh", "Mở khung chat chi tiết", str(opened and has_back), opened and has_back)


@pytest.mark.superchat
def test_ch_28_verify_chat_input_inside_conversation(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_chat(driver)
    driver.click_desc_contains("Nguyễn Hải Ninh", timeout=4.0)
    driver.sleep(1.2)
    has_input = driver.d(className="android.widget.EditText").exists
    steps.verify("Kiểm tra ô nhập tin nhắn trong hội thoại", "Mở hội thoại", "Hiển thị EditText nhập tin nhắn", str(has_input), has_input)


@pytest.mark.superchat
def test_ch_29_back_from_conversation_to_list(driver: AndroidDriver, steps: StepTracker) -> None:
    chat = _open_chat(driver)
    driver.click_desc_contains("Nguyễn Hải Ninh", timeout=4.0)
    driver.sleep(1.0)
    chat.click_back()
    ok = chat.is_loaded(timeout=4.0)
    steps.verify("Quay lại danh sách SuperChat", "Tap Quay lại", "Về danh sách SuperChat", str(ok), ok)


@pytest.mark.superchat
def test_ch_30_exit_chat_to_home(driver: AndroidDriver, steps: StepTracker) -> None:
    chat = _open_chat(driver)
    chat.go_home()
    ok = HomePage(driver).is_loaded()
    steps.verify("Thoát SuperChat về Trang chủ", "Quay lại", "Về Trang chủ", str(ok), ok)

