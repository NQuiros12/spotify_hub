from services.request.request_handler import (
    get_urls_by_name,
    get_urls_by_spotify_url,
    get_urls_by_current_track,
)
from services.clipboard import copy_to_clipboard
from objects.responses import ResponseURL
from typer import Typer
import typer

app = Typer()


def _format_track(result: ResponseURL, show_image: bool = False) -> str:
    lines = [
        f"Spotify URL:   {result.spotify_url}",
        f"YouTube URL:   {result.youtube_url}",
        f"Song:          {result.song_name}",
        f"Artist:        {result.artist_name}",
    ]
    if show_image and result.image_url:
        lines.append(f"Album Artwork: {result.image_url}")
    return "\n".join(lines)


def _print_track(result: ResponseURL, show_image: bool = False) -> None:
    output = _format_track(result, show_image)
    print(output)
    copy_to_clipboard(output)


@app.callback(invoke_without_command=True)
def default(ctx: typer.Context, show_image: bool = False) -> None:
    """Show currently playing Spotify track."""
    if ctx.invoked_subcommand is not None:
        return
    result = get_urls_by_current_track()
    if result:
        _print_track(result, show_image)
    else:
        print("No track detected playing on Spotify.")
        raise typer.Exit(1)


@app.command(name="name")
def url_by_name(track_name: str, show_image: bool = False) -> None:
    """Search by track name."""
    result = get_urls_by_name(track_name)
    if result:
        _print_track(result, show_image)
    else:
        print("No results found.")
        raise typer.Exit(1)


@app.command(name="url")
def url_by_url(spotify_url: str, show_image: bool = False) -> None:
    """Search by Spotify URL."""
    result = get_urls_by_spotify_url(spotify_url)
    if result:
        _print_track(result, show_image)
    else:
        print("No results found.")
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
