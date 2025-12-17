
import asyncio
from typing import List
from forums.fetch.fetch import BaseFetcher

class UpdateDetector:
    class DetectorInstance:
        cache: list
        fetcher: BaseFetcher

        def __init__(self):
            self.cache = []
            self.fetcher: BaseFetcher = None
            self.is_first_run = True

        def set_fetcher(self, fetcher: BaseFetcher):
            self.fetcher = fetcher
            return self
        
        async def detect_new_feed(self):
            if not self.fetcher:
                raise ValueError("Fetcher is not set.")
            new_feeds = await self.fetcher.fetch_latest_feed()
            new_detected_feeds = [feed for feed in new_feeds if feed not in self.cache]
            for feed in new_detected_feeds:
                self.cache.append(feed)
            if self.is_first_run:
                self.is_first_run = False
                return []
            else:
                return new_detected_feeds
        
    def __init__(self):
        self.detectors: List[UpdateDetector.DetectorInstance] = []

    def register_detector(self, detector: BaseFetcher):
        detector_instance = UpdateDetector.DetectorInstance().set_fetcher(detector)
        self.detectors.append(detector_instance)
        return self
    
    async def detect(self):
        all_new_feeds = []
        func_list = []
        for detector in self.detectors:
            func_list.append(asyncio.ensure_future(detector.detect_new_feed()))
        results = await asyncio.gather(*func_list)
        for new_feeds in results:
            all_new_feeds.extend(new_feeds)
        return all_new_feeds