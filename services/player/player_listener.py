import subprocess
import re


def get_current_spotify_track() -> str | None:
    """
    Get currently playing Spotify track via D-Bus MPRIS.
    Returns "Artist - Title" string or None if nothing playing.
    """
    try:
        result = subprocess.run(
            [
                "dbus-send",
                "--print-reply",
                "--dest=org.mpris.MediaPlayer2.spotify",
                "/org/mpris/MediaPlayer2",
                "org.freedesktop.DBus.Properties.Get",
                "string:org.mpris.MediaPlayer2.Player",
                "string:Metadata",
            ],
            capture_output=True,
            text=True,
            timeout=3,
        )
        if result.returncode != 0:
            return None

        output = result.stdout

        # Extract title: line after `xesam:title` contains `string "..."`
        title_match = re.search(r'xesam:title".*?string "([^"]+)"', output, re.DOTALL)
        # Extract artist: line after `xesam:artist` array contains `string "..."`
        artist_match = re.search(r'xesam:artist".*?string "([^"]+)"', output, re.DOTALL)

        if title_match and artist_match:
            return f"{artist_match.group(1)} - {title_match.group(1)}"
        return None
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return None
