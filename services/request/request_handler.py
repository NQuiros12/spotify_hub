from services.spotify.spotify_wrapper import SpotifyWrapper
from services.youtube.youtube_wrapper import ytmusic
from services.player.player_listener import get_current_spotify_track
from objects.responses import ResponseURL
import os
from dotenv import load_dotenv
load_dotenv()

SPOTIFY_CLIENT = os.environ["SPOTIFY_CLIENT"]
SPOTIFY_SECRET = os.environ["SPOTIFY_SECRET"]

spotify_handler = SpotifyWrapper(client_id=SPOTIFY_CLIENT, client_secret=SPOTIFY_SECRET)


def _youtube_url(search_query: str) -> str | None:
    results = ytmusic.search(query=search_query)
    if results:
        return f"https://music.youtube.com/watch?v={results[0]['videoId']}"
    return None


def get_urls_by_name(track_name: str) -> ResponseURL | None:
    """Search by track name, return ResponseURL or None."""
    spotify_results = spotify_handler.search_tracks(query=track_name, limit=1)

    items = spotify_results.get('tracks', {}).get('items', [])
    if not items:
        return None

    track = items[0]
    artist_name = track['artists'][0]['name']
    track_title = track['name']
    spotify_url = track['external_urls']['spotify']
    images = track.get('album', {}).get('images', [])
    image_url = images[0]['url'] if images else ''

    youtube_url = _youtube_url(f"{artist_name} {track_title} official music video")

    return ResponseURL(
        spotify_url=spotify_url,
        youtube_url=youtube_url or '',
        song_name=track_title,
        artist_name=artist_name,
        image_url=image_url,
    )


def get_urls_by_spotify_url(spotify_url: str) -> ResponseURL | None:
    """Search by Spotify URL, return ResponseURL or None."""
    try:
        track_id = spotify_url.split("track/")[1].split("?")[0]
    except IndexError:
        return None

    track = spotify_handler.get_track(track_id)
    if not track:
        return None

    youtube_url = _youtube_url(f"{track.artist_name} {track.song_name} official music video")
    track.youtube_url = youtube_url or ''
    return track


def get_urls_by_current_track() -> ResponseURL | None:
    """Detect currently playing Spotify track via D-Bus, return ResponseURL or None."""
    current = get_current_spotify_track()
    if not current:
        return None
    return get_urls_by_name(current)
