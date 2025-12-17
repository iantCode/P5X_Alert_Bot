from forums.fetch.fetch import BaseFetcher
from forums.feed.jp_feed import JPFeed
from datetime import datetime

class JPFetcher(BaseFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_url("https://p5x.jp/news/data/news.txt")
        self.base_url = "https://p5x.jp/news/details"
        self.feed_class = JPFeed

    def set_base_url(self, base_url: str):
        self.base_url = base_url
        return self
    
    def set_feed_class(self, feed_class):
        self.feed_class = feed_class
        return self

    async def process_data(self, resp: str):
        board = []
        for i in resp["news"][:3]:
            created_time_str = f"{i['year']}-{i['month']}-{i['day']}"
            created_time = int(datetime.strptime(created_time_str, "%Y-%m-%d").timestamp())
            if not self.check_last_time(created_time):
                continue
            new_feed = self.feed_class()
            new_feed = new_feed.set_title(i['text'])\
                .set_url(f"{self.base_url}/{i['link']}")

            board.append(new_feed)
        
        return board