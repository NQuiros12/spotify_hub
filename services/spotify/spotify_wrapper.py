import requests
import base64
from typing import Dict
from objects.responses import ResponseURL

class SpotifyWrapper:
    def __init__(self, client_id: str, client_secret: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.access_token = None
        self.base_url = "https://api.spotify.com/v1"

    def get_access_token(self) -> str:
        """Get access token using client credentials flow"""
        auth_url = "https://accounts.spotify.com/api/token"

        # Encode credentials
        credentials = f"{self.client_id}:{self.client_secret}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()

        headers = {
            "Authorization": f"Basic {encoded_credentials}",
            "Content-Type": "application/x-www-form-urlencoded",
        }

        data = {"grant_type": "client_credentials"}

        response = requests.post(auth_url, headers=headers, data=data)
        response.raise_for_status()

        token_data = response.json()
        self.access_token = token_data["access_token"]
        return self.access_token

    def _get_headers(self) -> Dict[str, str]:
        """Get authorization headers"""
        if not self.access_token:
            self.get_access_token()

        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    def search_tracks(self, query: str, limit: int = 20) -> ResponseURL:
        """Search for tracks on Spotify"""
        url = f"{self.base_url}/search"
        params = {"q": query, "type": "track", "limit": limit}

        response = requests.get(url, headers=self._get_headers(), params=params)
        response.raise_for_status()
        response_model = ResponseURL(response)
        return response_model

    def get_track(self, track_id: str) -> Dict:
        """Get track information by ID"""
        url = f"{self.base_url}/tracks/{track_id}"

        response = requests.get(url, headers=self._get_headers())
        response.raise_for_status()
        response_json = response.json()
        response_model = construct_response(response_json) 
        return response_model

    def get_artist(self, artist_id: str) -> Dict:
        """Get artist information by ID"""
        url = f"{self.base_url}/artists/{artist_id}"

        response = requests.get(url, headers=self._get_headers())
        response.raise_for_status()
        return response.json()

    def get_artist_top_tracks(self, artist_id: str, market: str = "US") -> Dict:
        """Get artist's top tracks"""
        url = f"{self.base_url}/artists/{artist_id}/top-tracks"
        params = {"market": market}

        response = requests.get(url, headers=self._get_headers(), params=params)
        response.raise_for_status()
        return response.json()

    def get_album(self, album_id: str) -> Dict:
        """Get album information by ID"""
        url = f"{self.base_url}/albums/{album_id}"

        response = requests.get(url, headers=self._get_headers())
        response.raise_for_status()
        return response.json()

    def get_featured_playlists(self, limit: int = 20) -> Dict:
        """Get featured playlists"""
        url = f"{self.base_url}/browse/featured-playlists"
        params = {"limit": limit}

        response = requests.get(url, headers=self._get_headers(), params=params)
        response.raise_for_status()
        return response.json()

def construct_response(data: Dict) -> ResponseURL:
    """Construct ResponseURL model from raw data"""
    spotify_url = data.get('external_urls', {}).get('spotify', '')
    song_name = data.get('name', '')
    # YouTube URL will be fetched separately, so we set it as an empty string here
    youtube_url = ''
    artist_name = data.get('artists', [{}])[0].get('name', '')
    # Get the largest album image (usually the first one)
    images = data.get('album', {}).get('images', [])
    image_url = images[0]['url'] if images else ''
    return ResponseURL(spotify_url=spotify_url, youtube_url=youtube_url, song_name=song_name, artist_name=artist_name, image_url=image_url)