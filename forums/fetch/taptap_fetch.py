from forums.fetch.fetch import BaseFetcher
from forums.feed.taptap_feed import TaptapFeed
from typing import List
from bs4 import BeautifulSoup

import json

class TaptapFetcher(BaseFetcher):
    def __init__(self):
        super().__init__()
        self = self.set_url("https://www.taptap.cn/app/305435/topic?type=official")\
        .set_headers({
            "host": "www.taptap.cn",
            "Accept": "*/*",
            "Accept-Encoding": "deflate, gzip"
        }).set_as_json(False)

    async def process_data(self, resp: str):
        soup = BeautifulSoup(resp, 'html.parser')
        boards: List[TaptapFeed] = []

        nuxt_data = soup.select_one("#__NUXT_DATA__")
        taptap_data = json.loads(nuxt_data.contents[0])

        start_index = taptap_data[0][1]
        data_index = taptap_data[start_index]["data"]
        forum_temp1 = taptap_data[data_index]["WHIb2xBpPT"]
        forum_temp2 = taptap_data[forum_temp1]["list"]
        forum_index_list = taptap_data[forum_temp2]

        for forum_index in forum_index_list:
            basic_data = taptap_data[forum_index]
            moment_index = taptap_data[basic_data["moment"]][1]
            moment_data = taptap_data[moment_index]
            url = f"https://www.taptap.cn/moment/{taptap_data[moment_data['id_str']]}"
            created_time = taptap_data[moment_data["created_time"]]
            if not self.check_last_time(created_time):
                continue
            topic = taptap_data[moment_data["topic"]]
            title = taptap_data[topic["title"]]
            try:
                image_index = taptap_data[topic["images"]][0]
                image = taptap_data[taptap_data[image_index]["original_url"]]
            except:
                image = None
            new_feed = TaptapFeed()
            new_feed = new_feed.set_title(title)\
                .set_url(url)\
                .set_image_url(image)
            boards.append(new_feed)
        return boards
