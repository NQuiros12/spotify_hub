from services.request.request_handler import get_urls_by_name, get_urls_by_spotify_url
from typer import Typer
app = Typer()


#Commands for the app
@app.command(name="name")
def url_by_name(track_name: str, show_image: bool = False):
    url_spotify, url_youtube, image_url = get_urls_by_name(track_name)
    if url_spotify and url_youtube:
        print(f"Spotify URL: {url_spotify}")
        print(f"YouTube Music URL: {url_youtube}")
        if show_image:
            print(f"Album Artwork: {image_url}")
    else:
        print("No results found.")
    # Example of searching for a track on Spotify and then get the url for the music video on YouTube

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