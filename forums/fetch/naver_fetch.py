from forums.fetch.fetch import BaseFetcher
from forums.feed.naver_feed import NaverFeed
from typing import List
from datetime import datetime

import json
import html

class NaverFetcher(BaseFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_url("https://comm-api.game.naver.com/nng_main/v1/community/lounge/P5X/feed?boardId=0&buffFilteringYN=N&limit=25&offset=0&order=NEW")


    async def process_data(self, resp: str):
        boards: List[NaverFeed] = []
        for feed in resp['content']['feeds']:
            if feed['user']['title'] and feed['user']['title']['name'] == "퍼펙트월드 게임즈":
                document_unparsed = feed['feed']['contents']
                document_parsed = html.unescape(document_unparsed)
                document = json.loads(document_parsed)  # Ensure the content is valid JSON
                created_time = int(datetime.strptime(feed['feed']['createdDate'], "%Y%m%d%H%M%S").timestamp())
                if not self.check_last_time(created_time):
                    continue
                image_url = ""
                for i in document["document"]["components"]:
                    if i['@ctype'] == 'image' and i["height"] > 200:
                        image_url = i['src']
                        break
                new_feed = NaverFeed()
                new_feed = new_feed.set_title(feed['feed']['title'])\
                    .set_url(f"https://game.naver.com/lounge/P5X/board/detail/{feed['feedId']}")\
                    .set_image_url(image_url)
                boards.append(new_feed)

        return boards
