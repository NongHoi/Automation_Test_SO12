"""Page Objects package for Super Office 12."""

from pages.account_page import AccountPage, NotificationsPage
from pages.apps_page import AppsPage
from pages.base_page import BasePage
from pages.files_page import FilesPage
from pages.home_page import HomePage
from pages.modules_pages import (
    SuperArtPage,
    SuperChatPage,
    SuperMailPage,
    SuperMeetingPage,
    SuperNotePage,
    SuperSheetPage,
    SuperSlidePage,
)
from pages.supersens_page import SuperSensPage
from pages.superwriter_page import SuperWriterPage

__all__ = [
    "AccountPage",
    "AppsPage",
    "BasePage",
    "FilesPage",
    "HomePage",
    "NotificationsPage",
    "SuperArtPage",
    "SuperChatPage",
    "SuperMailPage",
    "SuperMeetingPage",
    "SuperNotePage",
    "SuperSensPage",
    "SuperSheetPage",
    "SuperSlidePage",
    "SuperWriterPage",
]
