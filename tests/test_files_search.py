"""Tests for the Files (Tệp) screen: sub-tabs and search input."""

import pytest

from core.driver import AndroidDriver
from pages import FilesPage


@pytest.mark.regression
def test_files_sub_tabs_switchable(driver: AndroidDriver) -> None:
    files = FilesPage(driver).open()
    assert files.is_loaded()

    for sub_tab in ("Yêu thích", "Thư mục", "Được chia sẻ", "Gần đây"):
        files.select_sub_tab(sub_tab)
        assert driver.exists_desc(sub_tab, timeout=3.0)


@pytest.mark.regression
def test_files_search_and_clear(driver: AndroidDriver) -> None:
    files = FilesPage(driver).open()
    assert files.is_loaded()

    files.search("Tài liệu")
    assert driver.exists_text_contains("Tài liệu", timeout=3.0)
    files.clear_search()

