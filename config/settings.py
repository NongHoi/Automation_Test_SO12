"""Configuration settings for Super Office 12 Android Automation on LDPlayer."""

from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"

# LDPlayer installation paths (override via environment variables if needed)
LDPLAYER_DIR = Path(os.getenv("LDPLAYER_DIR", r"C:\LDPlayer\LDPlayer9"))
LDCONSOLE_EXE = LDPLAYER_DIR / "ldconsole.exe"
ADB_EXE = LDPLAYER_DIR / "adb.exe"

# LDPlayer instance & ADB target
LDPLAYER_INDEX = int(os.getenv("LDPLAYER_INDEX", "0"))
LDPLAYER_NAME = os.getenv("LDPLAYER_NAME", "LDPlayer")
DEVICE_SERIAL = os.getenv("ANDROID_SERIAL", "emulator-5554")

# Target Application: Super Office 12
APP_PACKAGE = "com.superoffice12.app"
APP_ACTIVITY = "com.superoffice12.app.MainActivity"

# Timing & timeouts (seconds)
DEFAULT_TIMEOUT = 10.0
APP_LAUNCH_TIMEOUT = 15.0
LDPLAYER_BOOT_TIMEOUT = 90.0

# Google Sheet Bug Report
GOOGLE_SHEET_ID = "1hdm797qEGuKUztGm2ko3igr4AsGbi6Rsh_Aftyjxx1s"
GOOGLE_SHEET_URL = f"https://docs.google.com/spreadsheets/d/{GOOGLE_SHEET_ID}/edit?usp=sharing"
GOOGLE_SHEET_CSV_URL = f"https://docs.google.com/spreadsheets/d/{GOOGLE_SHEET_ID}/export?format=csv"

