from services.spotify.spotify_wrapper import SpotifyWrapper
from services.youtube.youtube_wrapper import YouTubeWrapper, ytmusic
import os
from dotenv import load_dotenv

load_dotenv()

SPOTIFY_CLIENT = os.environ["SPOTIFY_CLIENT"]
SPOTIFY_SECRET = os.environ["SPOTIFY_SECRET"]

spotify_handler = SpotifyWrapper(client_id=SPOTIFY_CLIENT, client_secret=SPOTIFY_SECRET)


def main(track_name: str):
    # Example of searching for a track on Spotify and then get the url for the music video on YouTube
    spotify_results = spotify_handler.search_tracks(query=track_name, limit=1) #TODO IMPLEMENT THIS FOR THE URL OF THE SONG
    if spotify_results['tracks']['items']:
        track = spotify_results['tracks']['items'][0]
        artist_name = track['artists'][0]['name']
        track_title = track['name']
        search_query = f"{artist_name} {track_title} official music video"
        #I also want the URL for sharing the song on spotify
        spotify_url = track['external_urls']['spotify']


        youtube_results = ytmusic.search(query=search_query)
        if youtube_results[0]:
            video_id = youtube_results[0]['videoId']
            video_url = f"https://music.youtube.com/watch?v={video_id}"
        else:
            print("No YouTube video found.")
    print(f"YT 🗣️: {video_url}")
    print(f"Spotify 🗣️: {spotify_url}")
if __name__ == "__main__":
    main("Killing time - Magdalena Bay")