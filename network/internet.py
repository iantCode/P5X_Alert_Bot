import asyncio
import aiohttp
import json

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36 Edg/143.0.0.0"
HEADERS = {"User-Agent": USER_AGENT}


class InternetNetwork():
    def __init__(self):
        self.headers = HEADERS
        self.params = {}
        self.ssl = True

    def set_headers(self, headers: dict):
        self.headers = headers
        self.headers["User-Agent"] = USER_AGENT
        return self
    
    def set_params(self, params: dict):
        self.params = params
        return self
    
    def set_ssl(self, ssl: bool):
        self.ssl = ssl
        return self
    
    async def head(self, url: str) -> aiohttp.ClientResponse:
        async with aiohttp.ClientSession() as session:
            try:
                resp = await asyncio.wait_for(session.head(url, params=self.params, headers=self.headers, ssl=self.ssl), 8)
            except asyncio.TimeoutError:
                await asyncio.sleep(5)
                return await self.head(url)
            return resp.status
    
    async def get(self, url: str, as_json: bool) -> aiohttp.ClientResponse:
        async with aiohttp.ClientSession() as session:
            try:
                resp = await asyncio.wait_for(session.get(url, params=self.params, headers=self.headers, ssl=self.ssl), 8)
            except asyncio.TimeoutError:
                await asyncio.sleep(5)
                return await self.get(url, as_json)
            if resp.status != 200:
                print(f"Request to {url} failed with status code {resp.status}")
            if as_json:
                try:
                    resp_json =  await resp.json()
                except:
                    try:
                        resp_json = await resp.json(content_type="text/plain")
                    except:
                        try:
                            resp_json = await resp.json(content_type="binary/octet-stream")
                        except:
                            resp_json_text = await resp.text()
                            resp_json_text = resp_json_text[::-1].replace(",}", "}", 1)[::-1]
                            resp_json = json.loads(resp_json_text)
                return resp_json
            else:
                try:
                    return await resp.text()
                except:
                    return await resp.read()