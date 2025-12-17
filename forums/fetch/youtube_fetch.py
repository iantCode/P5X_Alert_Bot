from forums.feed.youtube_feed import *
from forums.fetch.fetch import BaseFetcher
from const.keys import GOOGLE_CLOUD_KEY

from datetime import datetime

class YoutubeFetcher(BaseFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_url("https://www.googleapis.com/youtube/v3/playlistItems")
        self.feed_class = KRYoutubeFeed

    def set_feed_class(self, feed_class):
        self.feed_class = feed_class
        return self
    
    async def process_data(self, resp):
        result = []

        for item in resp['items']:
            latest_time = item['snippet']['publishedAt']
            created_at = int(datetime.fromisoformat(latest_time.replace('Z', '+00:00')).timestamp())
            if not self.check_last_time(created_at):
                continue
            title: str = item['snippet']['title']
            if not self.verify_title(title):
                continue
            desc = item['snippet']['description']
            if 'maxres' in item['snippet']['thumbnails']:
                thumb_url = item['snippet']['thumbnails']['maxres']['url']
            elif 'high' in item['snippet']['thumbnails']:
                thumb_url = item['snippet']['thumbnails']['high']['url']
            else:
                thumb_url = item['snippet']['thumbnails']['default']['url']
            new_video = self.feed_class().set_title(title)\
                .set_url(f'https://youtu.be/{item["snippet"]["resourceId"]["videoId"]}')\
                .set_description(desc)\
                .set_image_url(thumb_url)
            result.append(new_video)
        
        return result
    
    def verify_title(self, title: str) -> bool:
        return True


class KRYoutubeFetcher(YoutubeFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_params({
            "key": GOOGLE_CLOUD_KEY,
            "playlistId": "UULFJVvGWkPHv-jHxijkAyk2Og",
            'part': "snippet"
        }).set_feed_class(KRYoutubeFeed)


class TWYoutubeFetcher(YoutubeFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_params({
            "key": GOOGLE_CLOUD_KEY,
            "playlistId": "UUkWATRRxt_qEtBvNcigWnIg",
            'part': "snippet"
        }).set_feed_class(TWYoutubeFeed)


class JPYoutubeFetcher(YoutubeFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_params({
            "key": GOOGLE_CLOUD_KEY,
            "playlistId": "UUDKOsemhPLrK4JnsZqkxHLA",
            'part': "snippet"
        }).set_feed_class(JPYoutubeFeed)

    def verify_title(self, title: str) -> bool:
        if "P5X" not in title.upper() and "THE PHANTOM X" not in title.upper() and "PERSONA X" not in title.upper():
            return False
        return True


class ENYoutubeFetcher(YoutubeFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_params({
            "key": GOOGLE_CLOUD_KEY,
            "playlistId": "UU0-xMcjUqIuM8wr4D-ZpD5A",
            'part': "snippet"
        }).set_feed_class(ENYoutubeFeed)


class SEAYoutubeFetcher(YoutubeFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_params({
            "key": GOOGLE_CLOUD_KEY,
            "playlistId": "UUHVLP4zwscRwWzgCRp47PZA",
            'part': "snippet"
        }).set_feed_class(SEAYoutubeFeed)