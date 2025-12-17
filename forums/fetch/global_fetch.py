from forums.fetch.jp_fetch import JPFetcher
from forums.feed.global_feed import GlobalFeed

class GlobalFetcher(JPFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_url("https://persona5x.com/news/data/news.txt")
        
        self = self.set_base_url("https://persona5x.com/news/details")\
        .set_feed_class(GlobalFeed)