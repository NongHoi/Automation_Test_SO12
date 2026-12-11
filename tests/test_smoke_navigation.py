"""Smoke tests for app launch and bottom tab navigation (excluding Account)."""

import pytest

from config.settings import APP_PACKAGE
from core.driver import AndroidDriver
from core.step_logger import StepTracker
from pages import AppsPage, FilesPage, HomePage, NotificationsPage


@pytest.mark.smoke
def test_app_in_foreground_and_home_loaded(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    pkg = driver.current_package()
    steps.verify(
        flow="Kiểm tra ứng dụng đang mở trên LDPlayer",
        input_data=f"Package: {APP_PACKAGE}",
        expected=f"Foreground package là {APP_PACKAGE}",
        actual=f"Foreground package: {pkg}",
        condition=pkg == APP_PACKAGE,
    )

    home = HomePage(driver)
    loaded = home.is_loaded()
    steps.verify(
        flow="Kiểm tra màn hình Trang chủ tải đầy đủ",
        input_data="Trang chủ",
        expected="Hiển thị các mini-app và tab Trang chủ",
        actual="Đã tải Trang chủ" if loaded else "Chưa tải được Trang chủ",
        condition=loaded,
    )


@pytest.mark.smoke
def test_bottom_navigation_tabs(
    driver: AndroidDriver, steps: StepTracker
) -> None:
    apps = AppsPage(driver).open()
    steps.verify(
        flow="Chuyển tab Ứng dụng",
        input_data="Tap tab 'Ứng dụng'",
        expected="Hiển thị màn hình Ứng dụng",
        actual="Đã mở tab Ứng dụng" if apps.is_loaded() else "Không mở được tab Ứng dụng",
        condition=apps.is_loaded(),
    )

    files = FilesPage(driver).open()
    steps.verify(
        flow="Chuyển tab Tệp",
        input_data="Tap tab 'Tệp'",
        expected="Hiển thị thanh tìm kiếm 'Tìm tệp' và tab 'Gần đây'",
        actual="Đã mở tab Tệp" if files.is_loaded() else "Không mở được tab Tệp",
        condition=files.is_loaded(),
    )

    notifications = NotificationsPage(driver).open()
    steps.verify(
        flow="Chuyển tab Thông báo",
        input_data="Tap tab 'Thông báo'",
        expected="Hiển thị danh sách Thông báo",
        actual="Đã mở tab Thông báo"
        if notifications.is_loaded()
        else "Không mở được tab Thông báo",
        condition=notifications.is_loaded(),
    )

    home = HomePage(driver)
    home.go_to_tab("Trang chủ")
    steps.verify(
        flow="Quay lại tab Trang chủ",
        input_data="Tap tab 'Trang chủ'",
        expected="Hiển thị lại màn hình Trang chủ",
        actual="Đã về Trang chủ" if home.is_loaded() else "Chưa về được Trang chủ",
        condition=home.is_loaded(),
    )
