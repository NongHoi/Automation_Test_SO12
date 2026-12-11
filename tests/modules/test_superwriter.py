"""Module test suite: SuperWriter (30+ test cases covering all buttons & AI flows)."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import HomePage, SuperWriterPage


def _open_writer(driver: AndroidDriver) -> SuperWriterPage:
    HomePage(driver).open_mini_app("SuperWriter")
    return SuperWriterPage(driver)


@pytest.mark.superwriter
def test_sw_01_open_module_from_home(driver: AndroidDriver, steps: StepTracker) -> None:
    writer = _open_writer(driver)
    ok = writer.is_loaded()
    steps.verify("Mở SuperWriter", "Tap SUPERWRITER", "Hiển thị màn hình SuperWriter", str(ok), ok)


@pytest.mark.superwriter
@pytest.mark.parametrize(
    "desc_label",
    [
        "Quay lại",
        "Tạo tài liệu mới",
        "Mở từ máy",
        "Ngành: Tất cả. Chọn ngành",
        "Tất cả",
        "Mẫu đơn",
        "Mẫu tờ khai",
    ],
)
def test_sw_02_to_08_landing_buttons_visible(
    driver: AndroidDriver, steps: StepTracker, desc_label: str
) -> None:
    _open_writer(driver)
    ok = driver.exists_desc(desc_label, timeout=4.0)
    steps.verify(
        f"Kiểm tra nút '{desc_label}' trên màn hình SuperWriter",
        desc_label,
        f"Hiển thị nút '{desc_label}'",
        "Hiển thị" if ok else "Không thấy",
        ok,
    )


@pytest.mark.superwriter
@pytest.mark.parametrize("text_label", ["SuperWriter", "Tạo tài liệu thông minh với AI", "Tài liệu gần đây", "Mẫu tài liệu"])
def test_sw_09_to_12_landing_texts_visible(
    driver: AndroidDriver, steps: StepTracker, text_label: str
) -> None:
    _open_writer(driver)
    ok = driver.exists_text(text_label, timeout=4.0)
    steps.verify(
        f"Kiểm tra nhãn '{text_label}' trên màn hình SuperWriter",
        text_label,
        f"Hiển thị '{text_label}'",
        "Hiển thị" if ok else "Không thấy",
        ok,
    )


@pytest.mark.superwriter
@pytest.mark.parametrize("cat_desc", ["Mẫu đơn", "Mẫu tờ khai", "Tất cả"])
def test_sw_13_to_15_template_category_filters(
    driver: AndroidDriver, steps: StepTracker, cat_desc: str
) -> None:
    _open_writer(driver)
    clicked = driver.click_desc(cat_desc)
    driver.sleep(0.8)
    steps.verify(
        f"Chọn bộ lọc mẫu '{cat_desc}'",
        f"Tap '{cat_desc}'",
        "Bộ lọc phản hồi không lỗi",
        "Đã chọn" if clicked else "Không bấm được",
        clicked,
    )


@pytest.mark.superwriter
def test_sw_16_open_industry_picker(driver: AndroidDriver, steps: StepTracker) -> None:
    _open_writer(driver)
    clicked = driver.click_desc("Ngành: Tất cả. Chọn ngành")
    driver.sleep(1.0)
    steps.verify("Mở danh sách chọn ngành", "Tap Chọn ngành", "Mở bộ chọn ngành", str(clicked), clicked)


@pytest.mark.superwriter
def test_sw_17_create_new_document_loads_editor(driver: AndroidDriver, steps: StepTracker) -> None:
    writer = _open_writer(driver)
    writer.create_new_document(timeout=45.0)
    ok = writer.is_editor_loaded(timeout=10.0)
    steps.verify("Tạo tài liệu mới", "Tap 'Tạo tài liệu mới'", "Mở trình soạn thảo", str(ok), ok)


@pytest.mark.superwriter
@pytest.mark.parametrize(
    "toolbar_desc",
    [
        "Quay lại",
        "Thêm thao tác",
        "Định dạng",
        "Tìm",
        "Bình luận",
        "Thay đổi",
        "Bố cục",
        "Ảnh",
        "Mở khung chat SuperSens",
        "Nói lệnh",
        "Gửi",
    ],
)
def test_sw_18_to_28_editor_toolbar_buttons(
    driver: AndroidDriver, steps: StepTracker, toolbar_desc: str
) -> None:
    writer = _open_writer(driver)
    writer.create_new_document(timeout=45.0)
    ok = driver.exists_desc(toolbar_desc, timeout=5.0)
    steps.verify(
        f"Kiểm tra nút công cụ '{toolbar_desc}' trong Editor",
        toolbar_desc,
        f"Hiển thị '{toolbar_desc}'",
        "Hiển thị" if ok else "Không thấy",
        ok,
    )


@pytest.mark.superwriter
def test_sw_29_editor_format_panel_toggle(driver: AndroidDriver, steps: StepTracker) -> None:
    writer = _open_writer(driver)
    writer.create_new_document(timeout=45.0)
    clicked = driver.click_desc("Định dạng")
    driver.sleep(1.0)
    steps.verify("Mở bảng Định dạng", "Tap 'Định dạng'", "Hiển thị tùy chọn định dạng", str(clicked), clicked)


@pytest.mark.superwriter
def test_sw_30_ai_write_and_verify_canvas_not_blank(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    writer = _open_writer(driver)
    writer.create_new_document(timeout=45.0)
    prompt = "Viết 2 câu ngắn giới thiệu ứng dụng Super Office 12."
    chat_out, doc_texts, diff_px, non_white_px, diff_pct = (
        writer.ask_ai_to_write_and_verify_canvas(prompt, timeout=60.0)
    )
    doc_combined = " | ".join(doc_texts).strip()
    ok = len(doc_combined) > 15 and diff_px > 1000 and non_white_px > 500
    steps.verify(
        "Yêu cầu AI viết & kiểm tra trang tài liệu không bị trắng",
        prompt,
        "Trang tài liệu có chữ (>15 ký tự) và pixel thay đổi (>1000 px)",
        f"Text={len(doc_combined)} ký tự | Pixel đổi={diff_px} ({diff_pct:.2f}%), non-white={non_white_px}",
        ok,
    )

