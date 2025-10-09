import requests
from typing import Dict, List, Optional, Any
from ytmusicapi import YTMusic
ytmusic = YTMusic()
class YouTubeWrapper:
    def __init__(self, api_key: str):
        """
        Initialize YouTube API wrapper.
        
        Args:
            api_key (str): YouTube Data API v3 key
        """
        self.api_key = api_key
        self.base_url = "https://www.googleapis.com/youtube/v3"
    
    def search(self, 
               query: str, 
               max_results: int = 25,
               order: str = "relevance",
               video_type: str = "any",
               part: str = "snippet") -> Dict[str, Any]:
        """
        Search for videos on YouTube.
        
        Args:
            query (str): Search query
            max_results (int): Maximum number of results (1-50)
            order (str): Order of results (relevance, date, rating, viewCount, title)
            video_type (str): Type of video (any, episode, movie)
            part (str): Parts to include in response
            
        Returns:
            Dict[str, Any]: API response
        """
        url = f"{self.base_url}/search"
        params = {
            "key": self.api_key,
            "q": query,
            "part": part,
            "type": "video",
            "maxResults": min(max_results, 50),
            "order": order,
            "videoType": video_type
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    
    def get_video_details(self, video_id: str, part: str = "snippet,statistics") -> Dict[str, Any]:
        """
        Get detailed information about a specific video.
        
        Args:
            video_id (str): YouTube video ID
            part (str): Parts to include in response
            
        Returns:
            Dict[str, Any]: API response
        """
        url = f"{self.base_url}/videos"
        params = {
            "key": self.api_key,
            "id": video_id,
            "part": part
        }
        
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()