from network.internet import InternetNetwork
import aiohttp

class BaseFetcher:
    url: str
    as_json: bool
    last_time: int
    headers: dict
    params: dict

    def __init__(self):
        self.url = ""
        self.as_json = True
        self.last_time = 0
        self.headers = {}
        self.params = {}
    
    def set_url(self, url: str):
        self.url = url
        return self
    
    def set_as_json(self, as_json: bool):
        self.as_json = as_json
        return self
    
    def set_last_time(self, last_time: int):
        self.last_time = last_time
        return self
    
    def set_headers(self, headers: dict):
        self.headers = headers
        return self
    
    def set_params(self, params: dict):
        self.params = params
        return self
    
    async def fetch_latest_feed(self):
        try:
            resp = await self.get()
            return await self.process_data(resp)
        except Exception as e:
            import traceback
            traceback.print_exc()
            return []
    
    async def get(self):
        network = InternetNetwork()\
            .set_headers(self.headers)\
            .set_params(self.params)
        return await network.get(self.url, self.as_json)
    
    async def head(self):
        network = InternetNetwork()\
            .set_headers(self.headers)\
            .set_params(self.params)
        return await network.head(self.url, self.as_json)
    
    async def process_data(self, resp: aiohttp.ClientResponse):
        pass

    def check_last_time(self, created_time: int) -> bool:
        if created_time < self.last_time:
            return False
        self = self.set_last_time(created_time)
        return True