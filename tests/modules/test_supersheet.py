"""Module test suite: SuperSheet Bảng tính (30+ test cases)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperSheetPage


def _open_sheet(driver: AndroidDriver) -> SuperSheetPage:
    HomePage(driver).open_mini_app("SuperSheet")
    return SuperSheetPage(driver)


@pytest.mark.supersheet
def test_sh_01_open_module(driver: AndroidDriver, steps: StepTracker) -> None:
    sheet = _open_sheet(driver)
    ok = sheet.is_loaded()
    steps.verify("Mở SuperSheet", "Tap SUPERSHEET", "Hiển thị SuperSheet", str(ok), ok)


@pytest.mark.supersheet
@pytest.mark.parametrize("desc_label", ["Quay lại", "Tạo bảng tính mới", "Mở từ máy"])
def test_sh_02_to_04_landing_buttons(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_sheet(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(f"Kiểm tra nút '{desc_label}'", desc_label, "Hiển thị", str(ok), ok)


@pytest.mark.supersheet
@pytest.mark.parametrize("text_label", ["SuperSheet", "Bảng tính thông minh với AI", "Bảng tính gần đây"])
def test_sh_05_to_07_landing_texts(
    driver: AndroidDriver, steps: StepTracker, text_label: str
) -> None:
    _open_sheet(driver)
    ok = driver.exists_text(text_label, timeout=4.0)
    steps.verify(f"Kiểm tra nhãn '{text_label}'", text_label, "Hiển thị", str(ok), ok)


@pytest.mark.supersheet
def test_sh_08_create_new_sheet_loads_editor(driver: AndroidDriver, steps: StepTracker) -> None:
    sheet = _open_sheet(driver)
    sheet.create_new_sheet(timeout=45.0)
    ok = sheet.is_editor_loaded(timeout=10.0)
    steps.verify("Tạo bảng tính mới", "Tap 'Tạo bảng tính mới'", "Mở trình bảng tính", str(ok), ok)


@pytest.mark.supersheet
@pytest.mark.parametrize(
    "toolbar_desc",
    [
        "Quay lại",
        "Hoàn tác",
        "Làm lại",
        "Thêm thao tác",
        "Chèn hàm",
        "Sửa",
        "Hỏi AI",
        "Thao tác",
        "Sao chép",
        "Cắt",
        "Dán. Nhấn giữ để dán đặc biệt",
        "Sheet1",
        "Thêm trang tính",
        "Mở khung chat SuperSens",
    ],
)
def test_sh_09_to_22_editor_toolbar_buttons(
    driver: AndroidDriver, steps: StepTracker, toolbar_desc: str
) -> None:
    sheet = _open_sheet(driver)
    sheet.create_new_sheet(timeout=45.0)
    ok = driver.exists_desc(toolbar_desc, timeout=5.0)
    steps.verify(f"Kiểm tra nút '{toolbar_desc}'", toolbar_desc, "Hiển thị", str(ok), ok)


@pytest.mark.supersheet
@pytest.mark.parametrize("editor_text", ["A1", "fx", "Nhập giá trị hoặc =công thức", "Sheet1"])
def test_sh_23_to_26_editor_elements(
    driver: AndroidDriver, steps: StepTracker, editor_text: str
) -> None:
    sheet = _open_sheet(driver)
    sheet.create_new_sheet(timeout=45.0)
    ok = driver.exists_text(editor_text, timeout=5.0)
    steps.verify(f"Kiểm tra phần tử '{editor_text}'", editor_text, "Hiển thị", str(ok), ok)


@pytest.mark.supersheet
def test_sh_27_open_insert_function_modal(driver: AndroidDriver, steps: StepTracker) -> None:
    sheet = _open_sheet(driver)
    sheet.create_new_sheet(timeout=45.0)
    driver.click_desc("Chèn hàm")
    driver.sleep(1.0)
    ok = driver.exists_text_contains("SUM", timeout=3.0) or driver.exists_text_contains("Hàm", timeout=3.0)
    steps.verify("Mở bảng Chèn hàm", "Tap 'Chèn hàm'", "Hiển thị danh sách hàm", str(ok), ok)


@pytest.mark.supersheet
def test_sh_28_open_add_sheet_dialog_and_cancel(driver: AndroidDriver, steps: StepTracker) -> None:
    sheet = _open_sheet(driver)
    sheet.create_new_sheet(timeout=45.0)
    driver.click_desc("Thêm trang tính")
    driver.sleep(0.8)
    has_dialog = driver.exists_desc("Lưu", timeout=3.0) and driver.exists_desc("Hủy", timeout=3.0)
    driver.click_desc("Hủy")
    steps.verify("Mở hộp thoại Thêm trang tính & Hủy", "Tap Thêm trang tính -> Hủy", "Hiển thị & đóng hộp thoại", str(has_dialog), has_dialog)


@pytest.mark.supersheet
def test_sh_29_open_ai_assistant_in_sheet(driver: AndroidDriver, steps: StepTracker) -> None:
    sheet = _open_sheet(driver)
    sheet.create_new_sheet(timeout=45.0)
    driver.click_desc("Hỏi AI")
    driver.sleep(1.0)
    ok = driver.exists_text_contains("SuperSens", timeout=3.0) or driver.d(className="android.widget.EditText").exists
    steps.verify("Mở trợ lý AI trong SuperSheet", "Tap 'Hỏi AI'", "Hiển thị khung AI", str(ok), ok)


@pytest.mark.supersheet
def test_sh_30_exit_sheet_to_home(driver: AndroidDriver, steps: StepTracker) -> None:
    sheet = _open_sheet(driver)
    sheet.go_home()
    ok = HomePage(driver).is_loaded()
    steps.verify("Thoát SuperSheet về Trang chủ", "Quay lại", "Về Trang chủ", str(ok), ok)

