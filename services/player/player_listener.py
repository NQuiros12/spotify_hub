from typing import Optional
import subprocess
import re

MPRIS_BUS = "org.mpris.MediaPlayer2.spotify"
MPRIS_PATH = "/org/mpris/MediaPlayer2"
MPRIS_IFACE = "org.freedesktop.DBus.Properties"
PLAYER_IFACE = "org.mpris.MediaPlayer2.Player"

def _extract_dbus_string(output: str, key: str) -> Optional[str]:
    match = re.search(
        rf'string "{key}"\s+variant\s+string "([^"]*)"',
        output,
    )
    if match:
        return match.group(1)
    return None

def _extract_dbus_string_array(output: str, key: str) -> Optional[list[str]]:
    block_match = re.search(
        rf'string "{key}"\s+variant\s+array \[([^\]]*)\]',
        output,
        re.DOTALL,
    )
    if not block_match:
        return None
    strings = re.findall(r'string "([^"]*)"', block_match.group(1))
    return strings if strings else None

def get_current_spotify_track() -> Optional[str]:
    """Return the current Spotify track as "Artist - Title", or None."""
    try:
        r = subprocess.run(
            [
                "dbus-send", "--session", "--print-reply",
                "--dest=" + MPRIS_BUS,
                MPRIS_PATH,
                MPRIS_IFACE + ".Get",
                "string:" + PLAYER_IFACE,
                "string:Metadata",
            ],
            capture_output=True, text=True, timeout=5,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None

    if r.returncode != 0:
        return None

    output = r.stdout
    artist_list = _extract_dbus_string_array(output, "xesam:artist")
    title = _extract_dbus_string(output, "xesam:title")

    if artist_list and title:
        return f"{artist_list[0]} - {title}"
    return None
