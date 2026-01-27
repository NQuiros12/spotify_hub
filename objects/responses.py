from pydantic import BaseModel, Field


class ResponseURL(BaseModel):
    spotify_url: str = Field()
    youtube_url: str = Field()
    song_name: str = Field()
    artist_name: str = Field()
    image_url: str = Field(default='')

class Result(ResponseURL):
    date_requested: str = Field(...)
    def __init__(self, response: ResponseURL):
        super().__init__(
            spotify_url=response.spotify_url,
            youtube_url=response.youtube_url,
            song_name=response.song_name,
            artist_name=response.artist_name,
            date_requested=str(__import__('datetime').datetime.now())
        )
