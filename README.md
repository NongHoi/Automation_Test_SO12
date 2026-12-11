# Super Office 12 Android Automation Test Tool (LDPlayer)

Công cụ automation test cho ứng dụng **Super Office 12** (`com.superoffice12.app`) chạy trên giả lập **LDPlayer** (`C:\LDPlayer\LDPlayer9`), sử dụng **Python + UIAutomator2 + Pytest + Pytest-HTML**.

## Cấu trúc dự án

- `config/settings.py`: Cấu hình đường dẫn LDPlayer, ADB, serial (`emulator-5554`), package (`com.superoffice12.app`), timeout.
- `core/ldplayer.py`: Quản lý LDPlayer qua `ldconsole.exe` (tự động kiểm tra/khởi động giả lập, kiểm tra ADB & package).
- `core/driver.py`: Wrapper `uiautomator2` hỗ trợ click, nhập text, đợi element, chụp ảnh màn hình.
- `pages/`: Mô hình Page Object cho các màn hình của Super Office 12 (`HomePage`, `AppsPage`, `FilesPage`, `NotificationsPage`, `AccountPage`, `SuperWriterPage`).
- `tests/`: Bộ test cases (`smoke` & `regression`), tự động chụp ảnh màn hình khi test fail và nhúng vào báo cáo HTML.
- `run_tests.py`: Script chạy test và xuất báo cáo HTML vào thư mục `reports/`.
- `inspect_ui.py`: Công cụ soi nhanh cây UI (`text`, `content-desc`, `resource-id`, `bounds`) của màn hình đang mở để mở rộng test case.

## Cách chạy test

Mở PowerShell tại thư mục dự án:

```powershell
# Chạy toàn bộ test suite và xuất báo cáo HTML
.\.venv\Scripts\python.exe run_tests.py --suite all --open-report

# Chỉ chạy smoke tests
.\.venv\Scripts\python.exe run_tests.py --suite smoke

# Chỉ chạy regression tests
.\.venv\Scripts\python.exe run_tests.py --suite regression
```

## Soi UI để viết thêm test case

Mở màn hình bạn muốn test trên LDPlayer, sau đó chạy:

```powershell
.\.venv\Scripts\python.exe inspect_ui.py
```

