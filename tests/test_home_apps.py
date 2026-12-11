"""Tests for the 9 mini-apps on Home screen and SuperWriter module."""

import pytest

from core.driver import AndroidDriver
from pages import HomePage, SuperWriterPage


@pytest.mark.regression
@pytest.mark.parametrize(
    "app_name",
    [name for name in HomePage.MINI_APPS.keys() if name != "SuperArt"],
)
def test_home_displays_all_mini_apps(driver: AndroidDriver, app_name: str) -> None:
    home = HomePage(driver)
    assert home.is_loaded()
    assert home.has_mini_app(app_name), f"Mini-app '{app_name}' is missing on Home screen."


@pytest.mark.smoke
def test_open_and_exit_superwriter(driver: AndroidDriver) -> None:
    home = HomePage(driver)
    home.open_mini_app("SuperWriter")

    writer = SuperWriterPage(driver)
    assert writer.is_loaded(), "SuperWriter screen did not open."
    assert writer.has_create_new_button(), "SuperWriter 'Tạo tài liệu mới' button missing."
    assert writer.has_open_local_button(), "SuperWriter 'Mở từ máy' button missing."

    writer.click_back()
    assert home.is_loaded(), "Did not return to Home screen after exiting SuperWriter."

