import os
import shutil
import subprocess
import sys


def _clipboard_commands() -> list[list[str]]:
    if sys.platform == "darwin":
        return [["pbcopy"]]
    if sys.platform == "win32":
        return [["clip"]]

    wayland = [["wl-copy"]]
    x11 = [
        ["xclip", "-selection", "clipboard"],
        ["xsel", "--clipboard", "--input"],
    ]
    if os.environ.get("WAYLAND_DISPLAY"):
        return wayland + x11
    return x11 + wayland


def copy_to_clipboard(text: str) -> bool:
    """Copy text to the system clipboard. Return True on success, False otherwise."""
    for cmd in _clipboard_commands():
        if not shutil.which(cmd[0]):
            continue
        try:
            r = subprocess.run(
                cmd,
                input=text,
                text=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=3,
            )
            if r.returncode == 0:
                return True
        except (OSError, subprocess.TimeoutExpired):
            continue
    return False
