from forums.feed.feed import BaseFeed

class NaverFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("네이버 라운지에서 새로운 글이 발견되었습니다.")\
        .set_server("kr")