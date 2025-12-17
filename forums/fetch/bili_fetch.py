
from bilibili_api import Credential, user
from forums.feed.bili_article_feed import BiliArticleFeed
from forums.feed.bili_video_feed import BiliVideoFeed
from forums.fetch.fetch import BaseFetcher

import json
from typing import List

class BiliFetcher(BaseFetcher):
    credential = None
    counter = -1

    def __init__(self):
        super().__init__()
        self.counter = 0
        with open("credential.json", "r", encoding="utf-8") as f:
            credential_data = json.load(f)
            self.credential = Credential(
                sessdata=credential_data.get("SESSDATA", ""),
                bili_jct=credential_data.get("BILIJCT", ""),
                buvid3=credential_data.get("BUVID3", ""),
                dedeuserid=credential_data.get("DEDEUSERID", ""),
                ac_time_value=credential_data.get("ACTIMEVALUE", ""),
            )

    async def fetch_latest_feed(self):
        self.counter += 1
        if self.counter % 200 == 0:
            await self.check_refresh_login()
        try:
            videos = await self.fetch_videos()
            articles = await self.fetch_articles()
            return videos + articles
        except Exception as e:
            import traceback
            traceback.print_exc()
            return []


    async def fetch_videos(self):
        u = user.User(1606210274, credential=self.credential)

        videos = await u.get_videos(ps=3)
        boards: List[BiliVideoFeed] = []
        for video in videos['list']['vlist']:
            created_time = video["created"]
            if not self.check_last_time(created_time):
                continue
            new_feed = BiliVideoFeed().set_title(video["title"])\
            .set_url(f"https://www.bilibili.com/video/{video['bvid']}")\
            .set_image_url(video["pic"])
            boards.append(new_feed)

        return boards
    

    async def fetch_articles(self):
        feed_class = BiliArticleFeed
        u = user.User(1606210274, credential=self.credential)

        articles = await u.get_dynamics_new()
        boards = []
        for article in articles['items']:
            if article['type'] in ['DYNAMIC_TYPE_AV', 'DYNAMIC_TYPE_FORWARD', 'DYNAMIC_TYPE_LIVE_RCMD']:
                continue
            created_time = int(article["modules"]["module_author"]["pub_ts"])
            if not self.check_last_time(created_time):
                continue
            image_url = article['modules']['module_dynamic']['major']['opus']['pics']
            if "title" in article['modules']['module_dynamic']['major']['opus'] and article['modules']['module_dynamic']['major']['opus']['title']:
                title = article['modules']['module_dynamic']['major']['opus']['title']
            else:
                title = article['modules']['module_dynamic']['major']['opus']['summary']['rich_text_nodes'][0]['text']
            if len(image_url) > 0:
                image_url = image_url[0]['url']
            else:
                image_url = ''
            new_feed = feed_class().set_title(title)\
                .set_url(f'https://www.bilibili.com/opus/{article["id_str"]}/')\
                .set_image_url(image_url)
            boards.append(new_feed)

        return boards


    async def check_refresh_login(self):
        need_refresh = await self.credential.check_refresh()
        if need_refresh:
            await self.credential.refresh()
            with open('credential.json', 'w', encoding='utf-8') as f:
                json_dump_data = {
                    "SESSDATA":  self.credential.sessdata,
                    "BILIJCT":  self.credential.bili_jct,
                    "BUVID3":  self.credential.buvid3,
                    "DEDEUSERID":  self.credential.dedeuserid,
                    "ACTIMEVALUE":  self.credential.ac_time_value
                }
                json.dump(json_dump_data, f, ensure_ascii=False, indent=4)