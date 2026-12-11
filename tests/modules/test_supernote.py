"""Module test suite: SuperNote Ghi chú (30+ test cases)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperNotePage


def _open_note(driver: AndroidDriver) -> SuperNotePage:
    HomePage(driver).open_mini_app("SuperNote")
    return SuperNotePage(driver)


@pytest.mark.supernote
def test_nt_01_open_module(driver: AndroidDriver, steps: StepTracker) -> None:
    note = _open_note(driver)
    ok = note.is_loaded()
    steps.verify("Mở SuperNote", "Tap SUPERNOTE", "Hiển thị SuperNote", str(ok), ok)


@pytest.mark.supernote
@pytest.mark.parametrize(
    "desc_label",
    [
        "Quay lại",
        "Nhập tệp Markdown từ máy",
        "Tất cả",
        "Gắn sao",
        "Gần đây",
        "Thùng rác",
        "Ghi chú mới",
    ],
)
def test_nt_02_to_08_landing_controls(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_note(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(f"Kiểm tra '{desc_label}'", desc_label, "Hiển thị", str(ok), ok)


@pytest.mark.supernote
@pytest.mark.parametrize("tab", ["Gắn sao", "Gần đây", "Thùng rác", "Tất cả"])
def test_nt_09_to_12_switch_tabs(
    driver: AndroidDriver, steps: StepTracker, tab: str
) -> None:
    note = _open_note(driver)
    note.select_tab(tab)
    ok = driver.exists_desc(tab, timeout=3.0)
    steps.verify(f"Chuyển tab '{tab}'", tab, "Chuyển tab thành công", str(ok), ok)


@pytest.mark.supernote
def test_nt_13_search_notes_input(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_note(driver)
    box = driver.d(text="Tìm kiếm ghi chú...")
    ok = box.wait(timeout=4.0)
    if ok:
        box.click()
        box.set_text("AutoTest")
        driver.sleep(0.6)
        box.clear_text()
    steps.verify("Tìm kiếm ghi chú", "AutoTest", "Ô tìm kiếm hoạt động", str(ok), ok)


@pytest.mark.supernote
@pytest.mark.parametrize(
    "editor_desc",
    [
        "Quay lại",
        "Xem trước ghi chú",
        "Thêm thao tác",
        "Tiêu đề",
        "In đậm",
        "In nghiêng",
        "Gạch ngang",
        "Danh sách dấu chấm",
        "Danh sách đánh số",
        "Danh sách việc cần làm",
        "Trích dẫn",
        "AI ghi chú",
        "Đọc ghi chú",
    ],
)
def test_nt_14_to_26_note_editor_toolbar(
    driver: AndroidDriver, steps: StepTracker, editor_desc: str
) -> None:
    note = _open_note(driver)
    note.click_new_note()
    ok = driver.exists_desc(editor_desc, timeout=4.0)
    steps.verify(f"Kiểm tra nút '{editor_desc}' trong trình soạn ghi chú", editor_desc, "Hiển thị", str(ok), ok)


@pytest.mark.supernote
def test_nt_27_editor_autosave_indicator(driver: AndroidDriver, steps: StepTracker) -> None:
    note = _open_note(driver)
    note.click_new_note()
    ok = driver.exists_text_contains("Đã lưu", timeout=4.0)
    steps.verify("Kiểm tra trạng thái Đã lưu", "Mở ghi chú mới", "Hiển thị Đã lưu", str(ok), ok)


@pytest.mark.supernote
def test_nt_28_apply_markdown_formatting_buttons(driver: AndroidDriver, steps: StepTracker) -> None:
    note = _open_note(driver)
    note.click_new_note()
    b1 = driver.click_desc("In đậm")
    b2 = driver.click_desc("Danh sách việc cần làm")
    steps.verify("Áp dụng định dạng In đậm & Checklist", "Tap In đậm + Checklist", "Nút định dạng hoạt động", str(b1 and b2), b1 and b2)


@pytest.mark.supernote
def test_nt_29_create_note_and_preview_rendered(driver: AndroidDriver, steps: StepTracker) -> None:
    note = _open_note(driver)
    note.click_new_note()
    editor = driver.d(className="android.widget.EditText")
    editor.click()
    title = "Ghi chú AutoTest"
    editor.set_text(f"# {title}\nNội dung kiểm thử tự động.")
    driver.sleep(1.0)
    driver.click_desc("Xem trước ghi chú")
    driver.sleep(1.0)
    ok = driver.exists_text_contains(title, timeout=4.0)
    steps.verify("Tạo ghi chú & Xem trước", title, f"Hiển thị '{title}' trên màn hình xem trước", str(ok), ok)


@pytest.mark.supernote
def test_nt_30_exit_note_to_home(driver: AndroidDriver, steps: StepTracker) -> None:
    note = _open_note(driver)
    note.go_home()
    ok = HomePage(driver).is_loaded()
    steps.verify("Thoát SuperNote về Trang chủ", "Quay lại", "Về Trang chủ", str(ok), ok)

