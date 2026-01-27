from services.spotify.spotify_wrapper import SpotifyWrapper
from services.youtube.youtube_wrapper import ytmusic
from objects.responses import Result
import os
from dotenv import load_dotenv
load_dotenv()

SPOTIFY_CLIENT = os.environ["SPOTIFY_CLIENT"]
SPOTIFY_SECRET = os.environ["SPOTIFY_SECRET"]

spotify_handler = SpotifyWrapper(client_id=SPOTIFY_CLIENT, client_secret=SPOTIFY_SECRET)
def get_urls_by_name(track_name: str):
    """
    Given a track name, search for it on Spotify and YouTube and return their URLs.
    """
    spotify_results = spotify_handler.search_tracks(query=track_name, limit=1) #TODO IMPLEMENT THIS FOR THE URL OF THE SONG
    
    if spotify_results['tracks']['items']:
        track = spotify_results['tracks']['items'][0]
        artist_name = track['artists'][0]['name']
        track_title = track['name']
        search_query = f"{artist_name} {track_title} official music video"
        #I also want the URL for sharing the song on spotify
        spotify_url = track['external_urls']['spotify']
        # Get album artwork
        images = track.get('album', {}).get('images', [])
        image_url = images[0]['url'] if images else ''

        youtube_results = ytmusic.search(query=search_query)
        if youtube_results[0]:
            video_id = youtube_results[0]['videoId']
            video_url = f"https://music.youtube.com/watch?v={video_id}"
        return spotify_url, video_url, image_url
    return None, None, None
def get_urls_by_spotify_url(spotify_url: str):
    """
    Given a Spotify track URL, extract the track ID, search for it on Spotify to get the artist and title,
    then search for the corresponding music video on YouTube and return both URLs.
    """
    try:
        track_id = spotify_url.split("track/")[1].split("?")[0]
    except IndexError:
        return None

    track = spotify_handler.get_track(track_id)
    if track:
        search_query = f"{track.artist_name} {track.song_name} official music video"
        youtube_results = ytmusic.search(query=search_query)
        if youtube_results:
            video_id = youtube_results[0]['videoId']
            video_url = f"https://music.youtube.com/watch?v={video_id}"
            track.youtube_url = video_url
            return Result.model_construct(**track.model_dump())
    return None, None