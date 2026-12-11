"""LDPlayer emulator management via ldconsole.exe."""

from __future__ import annotations

import os
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path
from typing import List, Optional

from config.settings import (
    ADB_EXE,
    LDCONSOLE_EXE,
    LDPLAYER_BOOT_TIMEOUT,
    LDPLAYER_DIR,
    LDPLAYER_INDEX,
)


@dataclass
class LDInstance:
    index: int
    name: str
    top_hwnd: int
    bind_hwnd: int
    is_running: bool
    pid: int
    vbox_pid: int
    width: int
    height: int
    dpi: int


class LDPlayerManager:
    """Wrapper around LDPlayer's ldconsole.exe and bundled adb.exe."""

    def __init__(
        self,
        ldconsole_path: Path = LDCONSOLE_EXE,
        adb_path: Path = ADB_EXE,
    ) -> None:
        self.ldconsole_path = Path(ldconsole_path)
        self.adb_path = Path(adb_path)
        self._ensure_adb_in_path()

    def _ensure_adb_in_path(self) -> None:
        ld_dir = str(LDPLAYER_DIR)
        current_path = os.environ.get("PATH", "")
        if ld_dir not in current_path:
            os.environ["PATH"] = f"{ld_dir};{current_path}"

    def _run_ldconsole(self, *args: str) -> str:
        if not self.ldconsole_path.exists():
            raise FileNotFoundError(f"ldconsole.exe not found at: {self.ldconsole_path}")
        result = subprocess.run(
            [str(self.ldconsole_path), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        return result.stdout.strip()

    def list_instances(self) -> List[LDInstance]:
        output = self._run_ldconsole("list2")
        instances: List[LDInstance] = []
        for line in output.splitlines():
            parts = line.strip().split(",")
            if len(parts) >= 10:
                instances.append(
                    LDInstance(
                        index=int(parts[0]),
                        name=parts[1],
                        top_hwnd=int(parts[2]),
                        bind_hwnd=int(parts[3]),
                        is_running=parts[4] == "1",
                        pid=int(parts[5]),
                        vbox_pid=int(parts[6]),
                        width=int(parts[7]),
                        height=int(parts[8]),
                        dpi=int(parts[9]),
                    )
                )
        return instances

    def is_running(self, index: int = LDPLAYER_INDEX) -> bool:
        for inst in self.list_instances():
            if inst.index == index:
                return inst.is_running
        return False

    def launch(self, index: int = LDPLAYER_INDEX) -> None:
        self._run_ldconsole("launch", "--index", str(index))

    def ensure_ready(
        self,
        index: int = LDPLAYER_INDEX,
        serial: str = "emulator-5554",
        timeout: float = LDPLAYER_BOOT_TIMEOUT,
    ) -> None:
        """Ensure LDPlayer instance is running, Android OS finished booting, and ADB is online."""
        if not self.is_running(index):
            self.launch(index)

        deadline = time.time() + timeout
        adb_online = False
        while time.time() < deadline:
            res = subprocess.run(
                [str(self.adb_path), "devices"],
                capture_output=True,
                text=True,
                check=False,
            )
            for line in res.stdout.splitlines():
                if serial in line and "\tdevice" in line:
                    adb_online = True
                    break
            if adb_online:
                break
            time.sleep(2.0)

        if not adb_online:
            raise TimeoutError(
                f"LDPlayer instance {index} ({serial}) ADB did not come online within {timeout}s."
            )

        # Wait for Android sys.boot_completed == 1 (handles cold boot)
        while time.time() < deadline:
            boot = subprocess.run(
                [str(self.adb_path), "-s", serial, "shell", "getprop", "sys.boot_completed"],
                capture_output=True,
                text=True,
                check=False,
            )
            if boot.stdout.strip() == "1":
                time.sleep(2.0)
                return
            time.sleep(2.0)

        raise TimeoutError(
            f"LDPlayer instance {index} ({serial}) OS did not finish booting within {timeout}s."
        )

    def get_installed_packages(self, serial: str = "emulator-5554") -> List[str]:
        res = subprocess.run(
            [str(self.adb_path), "-s", serial, "shell", "pm", "list", "packages", "-3"],
            capture_output=True,
            text=True,
            check=True,
        )
        return [
            line.replace("package:", "").strip()
            for line in res.stdout.splitlines()
            if line.strip()
        ]

