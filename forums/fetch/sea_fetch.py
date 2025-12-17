from forums.fetch.tw_fetch import TWFetcher
from forums.feed.sea_feed import SEAFeed

class SEAFetcher(TWFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_url("https://www.p5x-sea.com/news/en/list_1.html")\
        .set_as_json(False)
        
        self = self.set_base_url("https://www.p5x-sea.com")\
        .set_feed_class(SEAFeed)