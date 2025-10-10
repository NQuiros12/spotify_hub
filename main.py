from services.request.request_handler import get_urls_by_name, get_urls_by_spotify_url
from typer import Typer
app = Typer()


#Commands for the app
@app.command(name="name")
def url_by_name(track_name: str):
    url_spotify, url_youtube = get_urls_by_name(track_name)
    if url_spotify and url_youtube:
        print(f"Spotify URL: {url_spotify}")
        print(f"YouTube Music URL: {url_youtube}")
    else:
        print("No results found.")
    # Example of searching for a track on Spotify and then get the url for the music video on YouTube

@app.command(name="url")
def url_by_url(spotify_url: str):
    url_spotify, url_youtube = get_urls_by_spotify_url(spotify_url)
    if url_spotify and url_youtube:
        print(f"Spotify URL: {url_spotify}")
        print(f"YouTube Music URL: {url_youtube}")
    else:
        print("No results found.")
    # Example of searching for a track on Spotify and then get the url for the music video on YouTube

if __name__ == "__main__":
    app()