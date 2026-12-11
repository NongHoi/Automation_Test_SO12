"""Module test suite: SuperSlide Trình chiếu (30+ test cases)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperSlidePage


def _open_slide(driver: AndroidDriver) -> SuperSlidePage:
    HomePage(driver).open_mini_app("SuperSlide")
    return SuperSlidePage(driver)


@pytest.mark.superslide
def test_sl_01_open_module(driver: AndroidDriver, steps: StepTracker) -> None:
    slide = _open_slide(driver)
    ok = slide.is_loaded()
    steps.verify("Mở SuperSlide", "Tap SUPERSLIDE", "Hiển thị SuperSlide", str(ok), ok)


@pytest.mark.superslide
@pytest.mark.parametrize("desc_label", ["Quay lại", "Tạo slide mới", "Mở từ máy"])
def test_sl_02_to_04_landing_buttons(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_slide(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(f"Kiểm tra nút '{desc_label}'", desc_label, "Hiển thị", str(ok), ok)


@pytest.mark.superslide
@pytest.mark.parametrize("text_label", ["SuperSlide", "Trình chiếu đẹp với AI", "Bài trình chiếu gần đây"])
def test_sl_05_to_07_landing_texts(
    driver: AndroidDriver, steps: StepTracker, text_label: str
) -> None:
    _open_slide(driver)
    ok = driver.exists_text(text_label, timeout=4.0)
    steps.verify(f"Kiểm tra nhãn '{text_label}'", text_label, "Hiển thị", str(ok), ok)


@pytest.mark.superslide
def test_sl_08_create_new_deck_loads_editor(driver: AndroidDriver, steps: StepTracker) -> None:
    slide = _open_slide(driver)
    slide.create_new_deck(timeout=45.0)
    ok = slide.is_editor_loaded(timeout=10.0)
    steps.verify("Tạo slide mới", "Tap 'Tạo slide mới'", "Mở trình soạn slide (1 / 1)", str(ok), ok)


@pytest.mark.superslide
@pytest.mark.parametrize(
    "toolbar_desc",
    [
        "Quay lại",
        "Hoàn tác",
        "Làm lại",
        "Thêm thao tác",
        "Trang chiếu mới",
        "Bố cục",
        "Chèn",
        "Thiết kế",
        "Ghi chú",
        "Trang chiếu 1",
        "Mở khung chat SuperSens",
        "Nói lệnh",
        "Đính kèm",
    ],
)
def test_sl_09_to_21_editor_toolbar_buttons(
    driver: AndroidDriver, steps: StepTracker, toolbar_desc: str
) -> None:
    slide = _open_slide(driver)
    slide.create_new_deck(timeout=45.0)
    ok = driver.exists_desc(toolbar_desc, timeout=5.0)
    steps.verify(f"Kiểm tra nút '{toolbar_desc}'", toolbar_desc, "Hiển thị", str(ok), ok)


@pytest.mark.superslide
@pytest.mark.parametrize(
    "layout_desc",
    [
        "Bố trí Blank",
        "Bố trí Title Slide",
        "Bố trí Title and Content",
        "Bố trí Section Header",
        "Bố trí Two Content",
        "Bố trí Title Only",
    ],
)
def test_sl_22_to_27_layout_picker_options(
    driver: AndroidDriver, steps: StepTracker, layout_desc: str
) -> None:
    slide = _open_slide(driver)
    slide.create_new_deck(timeout=45.0)
    driver.click_desc("Trang chiếu mới")
    driver.sleep(1.0)
    ok = driver.exists_desc(layout_desc, timeout=4.0)
    steps.verify(f"Kiểm tra bố trí '{layout_desc}'", layout_desc, "Hiển thị trong modal", str(ok), ok)


@pytest.mark.superslide
def test_sl_28_add_new_slide_updates_counter(driver: AndroidDriver, steps: StepTracker) -> None:
    slide = _open_slide(driver)
    slide.create_new_deck(timeout=45.0)
    slide.add_new_slide("Bố trí Title and Content")
    ok = driver.exists_text("2 / 2", timeout=5.0) or driver.exists_desc("Trang chiếu 2", timeout=3.0)
    steps.verify("Thêm trang chiếu mới", "Chọn Title and Content", "Hiển thị 2 / 2", str(ok), ok)


@pytest.mark.superslide
def test_sl_29_open_notes_panel(driver: AndroidDriver, steps: StepTracker) -> None:
    slide = _open_slide(driver)
    slide.create_new_deck(timeout=45.0)
    clicked = driver.click_desc("Ghi chú")
    driver.sleep(0.8)
    steps.verify("Mở bảng Ghi chú diễn giả", "Tap 'Ghi chú'", "Mở thành công", str(clicked), clicked)


@pytest.mark.superslide
def test_sl_30_exit_slide_to_home(driver: AndroidDriver, steps: StepTracker) -> None:
    slide = _open_slide(driver)
    slide.go_home()
    ok = HomePage(driver).is_loaded()
    steps.verify("Thoát SuperSlide về Trang chủ", "Quay lại", "Về Trang chủ", str(ok), ok)

