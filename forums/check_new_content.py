from forums.detect.detector import UpdateDetector
from forums.fetch.bili_fetch import BiliFetcher
from forums.fetch.global_fetch import GlobalFetcher
from forums.fetch.jp_fetch import JPFetcher
from forums.fetch.naver_fetch import NaverFetcher
from forums.fetch.sea_fetch import SEAFetcher
from forums.fetch.taptap_fetch import TaptapFetcher
from forums.fetch.tw_fetch import TWFetcher
from forums.fetch.youtube_fetch import KRYoutubeFetcher, JPYoutubeFetcher, TWYoutubeFetcher, ENYoutubeFetcher, SEAYoutubeFetcher

import math
import asyncio
import random
from datetime import datetime

async def check_new_content():
    from bot.post import post_feed

    update_detector = UpdateDetector()
    update_detector.register_detector(BiliFetcher())\
    .register_detector(JPFetcher())\
    .register_detector(GlobalFetcher())\
    .register_detector(NaverFetcher())\
    .register_detector(SEAFetcher())\
    .register_detector(TaptapFetcher())\
    .register_detector(TWFetcher())
    # .register_detector(KRYoutubeFetcher())\
    # .register_detector(JPYoutubeFetcher())\
    # .register_detector(TWYoutubeFetcher())\
    # .register_detector(ENYoutubeFetcher())\
    # .register_detector(SEAYoutubeFetcher())

    while True:
        current_time = datetime.now()
        print("[API] checking", current_time)
        new_feeds = await update_detector.detect()
        for feed in new_feeds:
            await post_feed(feed)
        print("[API] checking end elapsed time:", datetime.now().timestamp() - current_time.timestamp())
        await asyncio.sleep(calc_next_time())
        

def calc_next_time() -> float:
    return math.ceil(datetime.now().timestamp() / 60) * 60 + 25 - datetime.now().timestamp() + random.random() * 10
