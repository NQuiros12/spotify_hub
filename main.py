from services.player import get_current_spotify_track
from services.request.request_handler import get_urls_by_name, get_urls_by_spotify_url
from typer import Typer, Exit
import typer
app = Typer()


@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    if ctx.invoked_subcommand is not None:
        return
    track = get_current_spotify_track()
    if track:
        _print_track(track)
    else:
        print("No track detected playing on Spotify.")
        print("Usage: python main.py name 'track name'")
        print("       python main.py url 'spotify_url'")
        raise Exit()


def _print_track(track_name: str, show_image: bool = False):
    result = get_urls_by_name(track_name)
    if result:
        print(f"Spotify URL: {result.spotify_url}")
        print(f"YouTube Music URL: {result.youtube_url}")
        print(f"Song Name: {result.song_name}")
        print(f"Artist Name: {result.artist_name}")
        if show_image:
            print(f"Album Artwork: {result.image_url}")
    else:
        print("No results found.")


#Commands for the app
@app.command(name="name")
def url_by_name(track_name: str, show_image: bool = False):
    _print_track(track_name, show_image)

@app.command(name="url")
def url_by_url(spotify_url: str, show_image: bool = False):
    result = get_urls_by_spotify_url(spotify_url)
    if result:
        print(f"Spotify URL: {result.spotify_url}")
        print(f"YouTube Music URL: {result.youtube_url}")
        print(f"Song Name: {result.song_name}")
        print(f"Artist Name: {result.artist_name}")
        if show_image:
            print(f"Album Artwork: {result.image_url}")
    else:
        print("No results found.")
    # Example of searching for a track on Spotify and then get the url for the music video on YouTube

if __name__ == "__main__":
    app()