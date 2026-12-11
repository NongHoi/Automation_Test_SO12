"""Utility script to inspect UI elements of the current Super Office 12 screen."""

from __future__ import annotations

import argparse
import xml.etree.ElementTree as ET

from core.driver import AndroidDriver
from core.ldplayer import LDPlayerManager


def main() -> None:
    parser = argparse.ArgumentParser(description="Dump current screen UI elements.")
    parser.add_argument("--serial", default="emulator-5554", help="ADB device serial.")
    parser.add_argument(
        "--all",
        action="store_true",
        help="Include non-clickable elements without text/content-desc.",
    )
    args = parser.parse_args()

    LDPlayerManager()
    driver = AndroidDriver(serial=args.serial).connect()
    print("Current app:", driver.d.app_current())
    print("-" * 80)

    root = ET.fromstring(driver.dump_hierarchy())
    for node in root.iter("node"):
        text = node.attrib.get("text", "")
        desc = node.attrib.get("content-desc", "")
        res_id = node.attrib.get("resource-id", "")
        clickable = node.attrib.get("clickable", "")
        cls = node.attrib.get("class", "").split(".")[-1]
        bounds = node.attrib.get("bounds", "")

        if args.all or text or desc or res_id or clickable == "true":
            print(
                f"{cls:14} | text={text!r} | desc={desc!r} | id={res_id!r} | click={clickable} | {bounds}"
            )


if __name__ == "__main__":
    main()

