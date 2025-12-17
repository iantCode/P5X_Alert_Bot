from forums.fetch.fetch import BaseFetcher
from forums.feed.tw_feed import TWFeed
from datetime import datetime
from bs4 import BeautifulSoup

import urllib.parse

class TWFetcher(BaseFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_url("https://www.p5x.com.tw/news/list_1.html")\
        .set_as_json(False)
        self.base_url = "https://www.p5x.com.tw"
        self.feed_class = TWFeed

    def set_base_url(self, base_url: str):
        self.base_url = base_url
        return self
    
    def set_feed_class(self, feed_class):
        self.feed_class = feed_class
        return self

    async def process_data(self, resp: str):
        soup = BeautifulSoup(resp, 'html.parser')
        boards = []
        
        for selected in soup.select('.latestnews-single', limit=3):
            created_time_str = selected.select_one('.newstime').get_text(strip=True)
            created_time = int(datetime.strptime(created_time_str, "%Y-%m-%d").timestamp())
            if not self.check_last_time(created_time):
                continue
            title = selected.select_one('.latestnews-title').get_text(strip=True)
            link = selected.find('a')['href']
            image_url = urllib.parse.quote(selected.find('img')['src']) if selected.find('img') else None
            new_feed = self.feed_class()
            new_feed = new_feed.set_title(title)\
                .set_url(urllib.parse.urljoin(self.base_url, link))\
                .set_image_url(urllib.parse.urljoin(self.base_url, image_url))
            boards.append(new_feed)
        return boards
