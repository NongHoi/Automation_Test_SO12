"""Module test suite: Files / Tệp (30+ test cases)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import FilesPage, HomePage


def _open_files(driver: AndroidDriver) -> FilesPage:
    return FilesPage(driver).open()


@pytest.mark.files
def test_fl_01_open_files_tab(driver: AndroidDriver, steps: StepTracker) -> None:
    files = _open_files(driver)
    ok = files.is_loaded()
    steps.verify("Mở tab Tệp", "Tap tab Tệp", "Hiển thị màn hình Tệp", str(ok), ok)


@pytest.mark.files
@pytest.mark.parametrize(
    "desc_label",
    [
        "Mở menu",
        "Sắp xếp: Mới cập nhật",
        "Chọn nhiều",
        "Gần đây",
        "Yêu thích",
        "Thư mục",
        "Được chia sẻ",
        "Tìm tệp",
    ],
)
def test_fl_02_to_09_ui_controls_visible(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_files(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(f"Kiểm tra '{desc_label}'", desc_label, "Hiển thị", str(ok), ok)


@pytest.mark.files
@pytest.mark.parametrize("cat_prefix", ["Tất cả", "Văn bản", "Bảng tính"])
def test_fl_10_to_12_category_chips_visible(
    driver: AndroidDriver, steps: StepTracker, cat_prefix: str
) -> None:
    _open_files(driver)
    ok = driver.exists_desc_contains(cat_prefix, timeout=4.0)
    steps.verify(f"Kiểm tra chip '{cat_prefix}'", cat_prefix, "Hiển thị", str(ok), ok)


@pytest.mark.files
@pytest.mark.parametrize("sub_tab", ["Yêu thích", "Thư mục", "Được chia sẻ", "Gần đây"])
def test_fl_13_to_16_switch_sub_tabs(
    driver: AndroidDriver, steps: StepTracker, sub_tab: str
) -> None:
    files = _open_files(driver)
    files.select_sub_tab(sub_tab)
    ok = driver.exists_desc(sub_tab, timeout=3.0)
    steps.verify(f"Chuyển sub-tab '{sub_tab}'", sub_tab, "Chuyển tab thành công", str(ok), ok)


@pytest.mark.files
@pytest.mark.parametrize("cat_prefix", ["Văn bản", "Bảng tính", "Tất cả"])
def test_fl_17_to_19_filter_by_category(
    driver: AndroidDriver, steps: StepTracker, cat_prefix: str
) -> None:
    _open_files(driver)
    clicked = driver.click_desc_contains(cat_prefix, timeout=4.0)
    driver.sleep(0.8)
    steps.verify(f"Lọc tệp theo '{cat_prefix}'", cat_prefix, "Lọc không lỗi", str(clicked), clicked)


@pytest.mark.files
@pytest.mark.parametrize("query", ["Tài liệu", "01-TKN", "CNKD", "Bảng tính", "nonexistent_file_999"])
def test_fl_20_to_24_search_files(
    driver: AndroidDriver, steps: StepTracker, query: str
) -> None:
    files = _open_files(driver)
    files.search(query)
    if "nonexistent" in query:
        ok = not driver.exists_text_contains("01-TKN", timeout=1.5)
    else:
        ok = driver.exists_text_contains(query, timeout=4.0)
    files.clear_search()
    steps.verify(f"Tìm kiếm tệp '{query}'", query, "Kết quả khớp mong đợi", str(ok), ok)


@pytest.mark.files
def test_fl_25_sort_menu_open_and_close(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_files(driver)
    clicked = driver.click_desc("Sắp xếp: Mới cập nhật")
    driver.sleep(0.8)
    driver.press_back()
    steps.verify("Mở tùy chọn Sắp xếp", "Tap Sắp xếp", "Mở menu sắp xếp", str(clicked), clicked)


@pytest.mark.files
def test_fl_26_multi_select_toggle(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_files(driver)
    clicked = driver.click_desc("Chọn nhiều")
    driver.sleep(0.8)
    driver.press_back()
    steps.verify("Bật/Tắt Chọn nhiều tệp", "Tap Chọn nhiều", "Chuyển chế độ chọn nhiều", str(clicked), clicked)


@pytest.mark.files
def test_fl_27_open_left_menu(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_files(driver)
    clicked = driver.click_desc("Mở menu")
    driver.sleep(0.8)
    driver.press_back()
    steps.verify("Mở menu bên trái", "Tap Mở menu", "Mở drawer menu", str(clicked), clicked)


@pytest.mark.files
@pytest.mark.parametrize("sub_tab", ["Yêu thích", "Thư mục", "Được chia sẻ"])
def test_fl_28_to_30_search_within_sub_tabs(
    driver: AndroidDriver, steps: StepTracker, sub_tab: str
) -> None:
    files = _open_files(driver)
    files.select_sub_tab(sub_tab)
    files.search("Tài liệu")
    files.clear_search()
    ok = driver.exists_desc(sub_tab, timeout=3.0)
    steps.verify(f"Tìm kiếm trong tab '{sub_tab}'", f"{sub_tab} + Tài liệu", "Không lỗi", str(ok), ok)

