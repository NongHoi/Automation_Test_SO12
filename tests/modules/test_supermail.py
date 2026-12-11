"""Module test suite: SuperMail Hộp thư (30+ test cases, includes sending mail to nonghoi2004@gmail.com)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperMailPage


def _open_mail(driver: AndroidDriver) -> SuperMailPage:
    HomePage(driver).open_mini_app("SuperMail")
    return SuperMailPage(driver)


@pytest.mark.supermail
def test_ml_01_open_module(driver: AndroidDriver, steps: StepTracker) -> None:
    mail = _open_mail(driver)
    ok = mail.is_loaded()
    steps.verify("Mở SuperMail", "Tap SUPERMAIL", "Hiển thị SuperMail", str(ok), ok)


@pytest.mark.supermail
@pytest.mark.parametrize(
    "desc_label",
    [
        "Quay lại",
        "Thư mục: Hộp thư đến",
        "Chọn nhiều",
        "Tìm trong thư",
        "Tất cả",
        "Chưa đọc",
        "Đính kèm",
        "Đề cập",
        "Soạn thư",
    ],
)
def test_ml_02_to_10_inbox_controls_visible(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_mail(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(f"Kiểm tra thành phần '{desc_label}'", desc_label, "Hiển thị", str(ok), ok)


@pytest.mark.supermail
def test_ml_11_user_email_displayed(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_mail(driver)
    ok = driver.exists_text("nonghoi2004@superoffice12.com", timeout=4.0)
    steps.verify("Kiểm tra địa chỉ mail tài khoản", "Header", "Hiển thị nonghoi2004@superoffice12.com", str(ok), ok)


@pytest.mark.supermail
@pytest.mark.parametrize("flt", ["Chưa đọc", "Đính kèm", "Đề cập", "Tất cả"])
def test_ml_12_to_15_filter_chips(
    driver: AndroidDriver, steps: StepTracker, flt: str
) -> None:
    mail = _open_mail(driver)
    mail.select_filter(flt)
    ok = driver.exists_desc(flt, timeout=3.0)
    steps.verify(f"Chọn bộ lọc '{flt}'", flt, "Lọc không lỗi", str(ok), ok)


@pytest.mark.supermail
@pytest.mark.parametrize("query", ["Khảo sát", "Test gui anh", "nonexistent_xyz_999"])
def test_ml_16_to_18_search_emails(
    driver: AndroidDriver, steps: StepTracker, query: str
) -> None:
    mail = _open_mail(driver)
    mail.search(query)
    if "nonexistent" in query:
        ok = not driver.exists_text_contains("Khảo sát", timeout=1.5)
    else:
        ok = driver.exists_text_contains(query, timeout=4.0)
    mail.clear_search()
    steps.verify(f"Tìm kiếm email '{query}'", query, "Kết quả khớp mong đợi", str(ok), ok)


@pytest.mark.supermail
def test_ml_19_toggle_multi_select_mode(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_mail(driver)
    clicked = driver.click_desc("Chọn nhiều")
    driver.sleep(0.8)
    steps.verify("Bật chế độ Chọn nhiều", "Tap Chọn nhiều", "Chuyển sang chế độ chọn", str(clicked), clicked)


@pytest.mark.supermail
def test_ml_20_open_folder_drawer(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_mail(driver)
    clicked = driver.click_desc("Thư mục: Hộp thư đến")
    driver.sleep(1.0)
    driver.press_back()
    steps.verify("Mở menu Thư mục", "Tap Thư mục: Hộp thư đến", "Mở danh sách thư mục", str(clicked), clicked)


@pytest.mark.supermail
@pytest.mark.parametrize(
    "compose_desc",
    [
        "Đóng",
        "Đính kèm tệp",
        "Nhờ AI viết thư",
        "Gửi thư",
        "Đến",
        "Thêm Cc và Bcc",
        "Tiêu đề",
        "Đổi chữ ký",
        "Gỡ chữ ký",
    ],
)
def test_ml_21_to_29_compose_screen_controls(
    driver: AndroidDriver, steps: StepTracker, compose_desc: str
) -> None:
    mail = _open_mail(driver)
    mail.open_compose()
    ok = driver.exists_desc(compose_desc, timeout=4.0)
    steps.verify(f"Kiểm tra nút '{compose_desc}' trong Soạn thư", compose_desc, "Hiển thị", str(ok), ok)


@pytest.mark.supermail
def test_ml_30_compose_and_send_email_to_nonghoi(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    mail = _open_mail(driver)
    to_addr = "nonghoi2004@gmail.com"
    subject = "AutoTest SuperMail - Kiểm thử gửi thư"
    body = "Email kiểm thử tự động từ bộ test Super Office 12 trên LDPlayer."
    mail.compose_and_send_email(to_addr=to_addr, subject=subject, body=body)
    ok = mail.is_loaded(timeout=8.0)
    steps.verify(
        "Soạn & gửi email tới nonghoi2004@gmail.com",
        f"Đến: {to_addr} | Tiêu đề: {subject}",
        "Gửi thư thành công & quay về Hộp thư đến",
        "Đã gửi & quay về Hộp thư đến" if ok else "Lỗi khi gửi thư",
        ok,
    )

