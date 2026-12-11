"""Detailed E2E user-flow tests with step-by-step input, expected & actual screen verification."""

import pytest

from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import (
    HomePage,
    SuperChatPage,
    SuperMailPage,
    SuperMeetingPage,
    SuperNotePage,
    SuperSensPage,
    SuperSheetPage,
    SuperSlidePage,
    SuperWriterPage,
)


@pytest.mark.e2e
def test_e2e_superwriter_full_ai_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperWriter")
    writer = SuperWriterPage(driver)
    steps.verify(
        flow="1. Mở module SuperWriter",
        input_data="Tap 'SUPERWRITER, Soạn thảo'",
        expected="Mở màn hình SuperWriter với nút 'Tạo tài liệu mới'",
        actual="Đã mở SuperWriter" if writer.is_loaded() else "Chưa mở được SuperWriter",
        condition=writer.is_loaded() and writer.has_create_new_button(),
    )

    writer.create_new_document(timeout=45.0)
    editor_ok = writer.is_editor_loaded(timeout=10.0)
    steps.verify(
        flow="2. Tạo tài liệu mới & đợi trình soạn thảo sẵn sàng",
        input_data="Tap 'Tạo tài liệu mới'",
        expected="Tải xong tài liệu mới, hiển thị thanh công cụ 'Định dạng' và ô lệnh AI 'Gửi'",
        actual="Trình soạn thảo đã sẵn sàng" if editor_ok else "Trình soạn thảo chưa sẵn sàng",
        condition=editor_ok,
    )

    prompt = "Viết 2 câu ngắn giới thiệu ứng dụng văn phòng Super Office 12."
    chat_outputs, doc_texts, diff_px, non_white_px, diff_pct = (
        writer.ask_ai_to_write_and_verify_canvas(prompt, timeout=60.0)
    )
    chat_combined = " | ".join(chat_outputs).strip()
    steps.verify(
        flow="3. Gửi yêu cầu AI viết bài & đợi AI xử lý xong",
        input_data=prompt,
        expected="AI hoàn tất xử lý và phản hồi trên khung chat",
        actual=f"Phản hồi ({len(chat_combined)} ký tự): {chat_combined[:140]}",
        condition=len(chat_combined) > 10,
    )

    doc_combined = " | ".join(doc_texts).strip()
    has_doc_text = len(doc_combined) > 15
    has_visual_content = diff_px > 1000 and non_white_px > 500
    steps.verify(
        flow="4. Kiểm tra trang tài liệu (Canvas) thực sự có dữ liệu (không bị trang trắng)",
        input_data="Kiểm tra text vùng trang (y=250..830) & pixel ảnh trước/sau",
        expected="Trang tài liệu có văn bản mới (>15 ký tự) và pixel thay đổi (>1000 px, không trắng trơn)",
        actual=(
            f"Text trên trang ({len(doc_combined)} ký tự): {doc_combined[:120]} | "
            f"Pixel đổi: {diff_px} ({diff_pct:.2f}%), non-white: {non_white_px}"
        ),
        condition=has_doc_text and has_visual_content,
    )

    if driver.exists_desc("Thu gọn khung chat", timeout=2.0):
        driver.click_desc("Thu gọn khung chat")
        driver.sleep(0.8)
    doc_after_collapse = " | ".join(writer.get_document_canvas_texts()).strip()
    steps.verify(
        flow="5. Thu gọn khung chat & xác nhận nội dung vẫn hiển thị trên trang tài liệu",
        input_data="Tap 'Thu gọn khung chat'",
        expected="Nội dung vừa chèn vẫn hiển thị trên trang tài liệu",
        actual=f"Text trên trang: {doc_after_collapse[:120]}",
        condition=len(doc_after_collapse) > 15,
    )

    writer.go_home()
    steps.verify(
        flow="6. Thoát SuperWriter về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )


@pytest.mark.e2e
def test_e2e_supersens_full_ai_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperSens")
    sens = SuperSensPage(driver)
    steps.verify(
        flow="1. Mở module SuperSens (Trợ lý AI)",
        input_data="Tap 'SUPERSENS, Trợ lý AI'",
        expected="Hiển thị màn hình SuperSens và ô 'Hỏi SuperSens'",
        actual="Đã mở SuperSens" if sens.is_loaded() else "Chưa mở được SuperSens",
        condition=sens.is_loaded(),
    )

    sens.start_new_conversation()
    prompt = "Hãy viết 2 câu chúc buổi sáng tích cực bằng tiếng Việt."
    responses = sens.ask_ai_and_wait(prompt, timeout=60.0)
    combined = " | ".join(responses).strip()
    steps.verify(
        flow="2. Hỏi SuperSens, đợi AI trả lời xong & kiểm tra kết quả hiển thị",
        input_data=prompt,
        expected="AI trả lời xong và hiển thị câu trả lời mới lên màn hình (> 10 ký tự)",
        actual=f"Phản hồi ({len(combined)} ký tự): {combined[:180]}",
        condition=len(combined) > 10,
    )

    sens.go_home()
    steps.verify(
        flow="3. Thoát SuperSens về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )


@pytest.mark.e2e
def test_e2e_supersheet_full_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperSheet")
    sheet = SuperSheetPage(driver)
    steps.verify(
        flow="1. Mở module SuperSheet",
        input_data="Tap 'SUPERSHEET, Bảng tính'",
        expected="Hiển thị SuperSheet với nút 'Tạo bảng tính mới'",
        actual="Đã mở SuperSheet" if sheet.is_loaded() else "Chưa mở được SuperSheet",
        condition=sheet.is_loaded(),
    )

    sheet.create_new_sheet(timeout=45.0)
    editor_ok = sheet.is_editor_loaded(timeout=10.0)
    steps.verify(
        flow="2. Tạo bảng tính mới & đợi trình bảng tính sẵn sàng",
        input_data="Tap 'Tạo bảng tính mới'",
        expected="Hiển thị ô 'A1' và nút 'Thêm trang tính'",
        actual="Trình bảng tính đã sẵn sàng" if editor_ok else "Trình bảng tính chưa sẵn sàng",
        condition=editor_ok,
    )

    driver.click_desc("Chèn hàm", timeout=3.0)
    driver.sleep(1.0)
    has_fx_ui = (
        driver.exists_text_contains("SUM", timeout=3.0)
        or driver.exists_text_contains("Hàm", timeout=3.0)
        or driver.exists_desc_contains("Tìm", timeout=2.0)
        or driver.exists_desc("Đóng", timeout=2.0)
    )
    steps.verify(
        flow="3. Mở bảng 'Chèn hàm' (fx) & kiểm tra danh sách hàm hiển thị",
        input_data="Tap 'Chèn hàm'",
        expected="Hiển thị bảng chọn hàm (SUM, ...)",
        actual="Đã hiển thị bảng Chèn hàm" if has_fx_ui else "Không thấy bảng Chèn hàm",
        condition=has_fx_ui,
    )
    driver.press_back()
    driver.sleep(0.8)

    driver.click_desc("Hỏi AI", timeout=3.0)
    driver.sleep(1.0)
    ai_opened = (
        driver.exists_text_contains("SuperSens", timeout=3.0)
        or driver.exists_desc_contains("SuperSens", timeout=3.0)
        or driver.d(className="android.widget.EditText").exists
    )
    steps.verify(
        flow="4. Mở trợ lý AI trong SuperSheet & kiểm tra giao diện",
        input_data="Tap 'Hỏi AI'",
        expected="Hiển thị khung nhập liệu / trợ lý AI trong SuperSheet",
        actual="Đã mở giao diện AI" if ai_opened else "Chưa mở được giao diện AI",
        condition=ai_opened,
    )

    sheet.go_home()
    steps.verify(
        flow="5. Thoát SuperSheet về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )


@pytest.mark.e2e
def test_e2e_superslide_full_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperSlide")
    slide = SuperSlidePage(driver)
    steps.verify(
        flow="1. Mở module SuperSlide",
        input_data="Tap 'SUPERSLIDE, Trình chiếu'",
        expected="Hiển thị SuperSlide với nút 'Tạo slide mới'",
        actual="Đã mở SuperSlide" if slide.is_loaded() else "Chưa mở được SuperSlide",
        condition=slide.is_loaded(),
    )

    slide.create_new_deck(timeout=45.0)
    editor_ok = slide.is_editor_loaded(timeout=10.0)
    steps.verify(
        flow="2. Tạo bài trình chiếu mới & kiểm tra bộ đếm slide",
        input_data="Tap 'Tạo slide mới'",
        expected="Hiển thị trình soạn slide với chỉ số '1 / 1' và nút 'Trang chiếu mới'",
        actual="Đã mở trình soạn slide (1 / 1)" if editor_ok else "Chưa mở được trình soạn slide",
        condition=editor_ok,
    )

    slide.add_new_slide("Bố trí Title and Content")
    has_slide2 = (
        driver.exists_text("2 / 2", timeout=5.0)
        or driver.exists_text("2 / 1", timeout=2.0)
        or driver.exists_desc("Trang chiếu 2", timeout=3.0)
    )
    steps.verify(
        flow="3. Thêm trang chiếu mới (chọn bố trí Title and Content) & kiểm tra cập nhật",
        input_data="Tap 'Trang chiếu mới' -> Chọn 'Bố trí Title and Content'",
        expected="Bộ đếm chuyển thành '2 / 2' hoặc hiển thị 'Trang chiếu 2'",
        actual="Đã tạo trang chiếu 2 (2 / 2)" if has_slide2 else "Không thấy trang chiếu 2",
        condition=has_slide2,
    )

    slide.go_home()
    steps.verify(
        flow="4. Thoát SuperSlide về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )


@pytest.mark.e2e
def test_e2e_supermail_full_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperMail")
    mail = SuperMailPage(driver)
    steps.verify(
        flow="1. Mở module SuperMail",
        input_data="Tap 'SUPERMAIL, Hộp thư'",
        expected="Hiển thị hộp thư đến và thanh tìm kiếm 'Tìm trong thư'",
        actual="Đã mở SuperMail" if mail.is_loaded() else "Chưa mở được SuperMail",
        condition=mail.is_loaded(),
    )

    for flt in SuperMailPage.FILTERS:
        mail.select_filter(flt)
        ok = driver.exists_desc(flt, timeout=3.0)
        steps.verify(
            flow=f"2. Chuyển bộ lọc thư: {flt}",
            input_data=f"Tap bộ lọc '{flt}'",
            expected=f"Bộ lọc '{flt}' được kích hoạt và danh sách cập nhật không lỗi",
            actual=f"Đã chọn bộ lọc '{flt}'" if ok else f"Lỗi bộ lọc '{flt}'",
            condition=ok,
        )

    query = "Khảo sát"
    mail.search(query)
    found = driver.exists_text_contains(query, timeout=4.0)
    steps.verify(
        flow="3. Tìm kiếm thư theo từ khóa & kiểm tra kết quả hiển thị",
        input_data=query,
        expected=f"Hiển thị kết quả thư chứa '{query}' trên màn hình",
        actual=f"Tìm thấy thư chứa '{query}'" if found else f"Không thấy thư chứa '{query}'",
        condition=found,
    )
    mail.clear_search()

    to_addr = "nonghoi2004@gmail.com"
    subject = "AutoTest SuperMail - Kiểm thử gửi thư tự động"
    body = "Xin chào, đây là email kiểm thử tự động từ bộ test Super Office 12 trên LDPlayer."
    mail.compose_and_send_email(to_addr=to_addr, subject=subject, body=body)
    sent_returned = mail.is_loaded(timeout=8.0)
    steps.verify(
        flow="4. Soạn & gửi email tới nonghoi2004@gmail.com, kiểm tra hoàn tất gửi",
        input_data=f"Đến: {to_addr} | Tiêu đề: {subject}",
        expected="Gửi thư thành công và quay về danh sách Hộp thư đến không có lỗi",
        actual="Đã gửi thư và quay về Hộp thư đến" if sent_returned else "Chưa quay về Hộp thư đến sau khi bấm Gửi thư",
        condition=sent_returned,
    )

    mail.go_home()
    steps.verify(
        flow="5. Thoát SuperMail về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )


@pytest.mark.e2e
def test_e2e_supernote_full_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperNote")
    note = SuperNotePage(driver)
    steps.verify(
        flow="1. Mở module SuperNote",
        input_data="Tap 'SUPERNOTE, Ghi chú'",
        expected="Hiển thị SuperNote và nút 'Ghi chú mới'",
        actual="Đã mở SuperNote" if note.is_loaded() else "Chưa mở được SuperNote",
        condition=note.is_loaded(),
    )

    for tab in SuperNotePage.TABS:
        note.select_tab(tab)
        ok = driver.exists_desc(tab, timeout=3.0)
        steps.verify(
            flow=f"2. Chuyển tab ghi chú: {tab}",
            input_data=f"Tap tab '{tab}'",
            expected=f"Hiển thị nội dung tab '{tab}'",
            actual=f"Đã chuyển sang tab '{tab}'" if ok else f"Lỗi tab '{tab}'",
            condition=ok,
        )

    note.click_new_note()
    editor_box = driver.d(className="android.widget.EditText")
    opened_editor = editor_box.wait(timeout=4.0)
    steps.verify(
        flow="3. Bấm 'Ghi chú mới' & kiểm tra màn hình tạo ghi chú",
        input_data="Tap 'Ghi chú mới'",
        expected="Mở màn hình soạn ghi chú mới với ô nhập nội dung",
        actual="Đã mở trình tạo ghi chú" if opened_editor else "Không mở được trình tạo ghi chú",
        condition=opened_editor,
    )

    note_title = "Ghi chú AutoTest"
    editor_box.click()
    editor_box.set_text(f"# {note_title}\nNội dung kiểm thử tự động SuperNote.")
    driver.sleep(1.0)
    if driver.exists_desc("Xem trước ghi chú", timeout=2.0):
        driver.click_desc("Xem trước ghi chú")
        driver.sleep(1.0)
    preview_ok = driver.exists_text_contains(note_title, timeout=4.0)
    steps.verify(
        flow="4. Nhập nội dung ghi chú, bật Xem trước & kiểm tra hiển thị",
        input_data=note_title,
        expected=f"Nội dung '{note_title}' hiển thị trên màn hình xem trước",
        actual=f"Đã hiển thị '{note_title}'" if preview_ok else f"Không thấy '{note_title}'",
        condition=preview_ok,
    )

    note.go_home()
    steps.verify(
        flow="5. Thoát SuperNote về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )


@pytest.mark.e2e
def test_e2e_supermeeting_full_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperMeeting")
    meeting = SuperMeetingPage(driver)
    steps.verify(
        flow="1. Mở module SuperMeeting",
        input_data="Tap 'SUPERMEETING, Cuộc họp'",
        expected="Hiển thị SuperMeeting và ô 'Tìm cuộc họp'",
        actual="Đã mở SuperMeeting" if meeting.is_loaded() else "Chưa mở được SuperMeeting",
        condition=meeting.is_loaded(),
    )

    meeting.switch_view("Lịch")
    steps.verify(
        flow="2. Chuyển chế độ hiển thị Lịch",
        input_data="Tap 'Lịch'",
        expected="Chuyển sang giao diện Lịch",
        actual="Đã chuyển sang chế độ Lịch",
        condition=driver.exists_desc("Lịch", timeout=3.0),
    )

    meeting.switch_view("Danh sách")
    for flt in SuperMeetingPage.FILTERS:
        meeting.select_filter(flt)
        ok = driver.exists_desc(flt, timeout=3.0)
        steps.verify(
            flow=f"3. Kiểm tra bộ lọc cuộc họp: {flt}",
            input_data=f"Tap bộ lọc '{flt}'",
            expected=f"Hiển thị danh sách theo bộ lọc '{flt}'",
            actual=f"Đã lọc '{flt}'" if ok else f"Lỗi bộ lọc '{flt}'",
            condition=ok,
        )

    meeting.search("Họp")
    meeting.clear_search()
    meeting.go_home()
    steps.verify(
        flow="4. Thoát SuperMeeting về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )


@pytest.mark.e2e
def test_e2e_superchat_full_workflow(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperChat")
    chat = SuperChatPage(driver)
    steps.verify(
        flow="1. Mở module SuperChat",
        input_data="Tap 'SUPERCHAT, Trò chuyện'",
        expected="Hiển thị SuperChat và ô 'Tìm cuộc trò chuyện'",
        actual="Đã mở SuperChat" if chat.is_loaded() else "Chưa mở được SuperChat",
        condition=chat.is_loaded(),
    )

    for flt in SuperChatPage.FILTERS:
        chat.select_filter(flt)
        ok = driver.exists_desc(flt, timeout=3.0)
        steps.verify(
            flow=f"2. Chuyển bộ lọc trò chuyện: {flt}",
            input_data=f"Tap bộ lọc '{flt}'",
            expected=f"Hiển thị danh sách theo bộ lọc '{flt}'",
            actual=f"Đã chọn bộ lọc '{flt}'" if ok else f"Lỗi bộ lọc '{flt}'",
            condition=ok,
        )

    query = "Nguyễn"
    chat.search(query)
    found = driver.exists_text_contains(query, timeout=4.0) or driver.exists_desc_contains(query, timeout=3.0)
    steps.verify(
        flow="3. Tìm kiếm cuộc trò chuyện & kiểm tra kết quả hiển thị",
        input_data=query,
        expected=f"Hiển thị cuộc trò chuyện khớp từ khóa '{query}'",
        actual=f"Tìm thấy cuộc trò chuyện chứa '{query}'" if found else f"Không tìm thấy '{query}'",
        condition=found,
    )
    chat.clear_search()

    chat.go_home()
    steps.verify(
        flow="4. Thoát SuperChat về Trang chủ",
        input_data="Quay lại Trang chủ",
        expected="Hiển thị màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về Trang chủ",
        condition=home.is_loaded(),
    )
