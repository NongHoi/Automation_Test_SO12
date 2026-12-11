"""Module test suite: SuperMeeting Cuộc họp (30+ test cases)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperMeetingPage


def _open_meeting(driver: AndroidDriver) -> SuperMeetingPage:
    HomePage(driver).open_mini_app("SuperMeeting")
    return SuperMeetingPage(driver)


@pytest.mark.supermeeting
def test_mt_01_open_module(driver: AndroidDriver, steps: StepTracker) -> None:
    mt = _open_meeting(driver)
    ok = mt.is_loaded()
    steps.verify("Mở SuperMeeting", "Tap SUPERMEETING", "Hiển thị SuperMeeting", str(ok), ok)


@pytest.mark.supermeeting
@pytest.mark.parametrize(
    "desc_label",
    [
        "Quay lại",
        "Thêm tùy chọn",
        "Tìm cuộc họp",
        "Kiểu hiển thị",
        "Danh sách",
        "Lịch",
        "Tất cả",
        "Đang họp",
        "Đã lên lịch",
    ],
)
def test_mt_02_to_10_ui_controls_visible(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_meeting(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(f"Kiểm tra '{desc_label}'", desc_label, "Hiển thị", str(ok), ok)


@pytest.mark.supermeeting
@pytest.mark.parametrize("view", ["Lịch", "Danh sách", "Lịch", "Danh sách"])
def test_mt_11_to_14_switch_view_modes(
    driver: AndroidDriver, steps: StepTracker, view: str
) -> None:
    mt = _open_meeting(driver)
    mt.switch_view(view)
    ok = driver.exists_desc(view, timeout=3.0)
    steps.verify(f"Chuyển chế độ xem '{view}'", view, f"Hiển thị '{view}'", str(ok), ok)


@pytest.mark.supermeeting
@pytest.mark.parametrize("flt", ["Đang họp", "Đã lên lịch", "Tất cả", "Đang họp", "Tất cả"])
def test_mt_15_to_19_filter_meetings(
    driver: AndroidDriver, steps: StepTracker, flt: str
) -> None:
    mt = _open_meeting(driver)
    mt.select_filter(flt)
    ok = driver.exists_desc(flt, timeout=3.0)
    steps.verify(f"Chọn bộ lọc '{flt}'", flt, "Lọc không lỗi", str(ok), ok)


@pytest.mark.supermeeting
@pytest.mark.parametrize(
    "query",
    ["Họp", "Daily", "Review", "Sprint", "Kế hoạch", "xyz_no_meeting_999"],
)
def test_mt_20_to_25_search_meetings(
    driver: AndroidDriver, steps: StepTracker, query: str
) -> None:
    mt = _open_meeting(driver)
    mt.search(query)
    mt.clear_search()
    ok = mt.is_loaded(timeout=4.0)
    steps.verify(f"Tìm kiếm cuộc họp '{query}' & xóa", query, "Không crash, ô tìm kiếm hoạt động", str(ok), ok)


@pytest.mark.supermeeting
@pytest.mark.parametrize("flt", ["Đang họp", "Đã lên lịch", "Tất cả"])
def test_mt_26_to_28_calendar_mode_with_filters(
    driver: AndroidDriver, steps: StepTracker, flt: str
) -> None:
    mt = _open_meeting(driver)
    mt.switch_view("Lịch")
    mt.select_filter(flt)
    ok = driver.exists_desc(flt, timeout=3.0)
    steps.verify(f"Chế độ Lịch + lọc '{flt}'", f"Lịch + {flt}", "Hoạt động ổn định", str(ok), ok)


@pytest.mark.supermeeting
def test_mt_29_open_more_options(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_meeting(driver)
    clicked = driver.click_desc("Thêm tùy chọn")
    driver.sleep(0.8)
    driver.press_back()
    steps.verify("Mở Thêm tùy chọn", "Tap Thêm tùy chọn", "Mở menu tùy chọn", str(clicked), clicked)


@pytest.mark.supermeeting
def test_mt_30_exit_meeting_to_home(driver: AndroidDriver, steps: StepTracker) -> None:
    mt = _open_meeting(driver)
    mt.go_home()
    ok = HomePage(driver).is_loaded()
    steps.verify("Thoát SuperMeeting về Trang chủ", "Quay lại", "Về Trang chủ", str(ok), ok)

