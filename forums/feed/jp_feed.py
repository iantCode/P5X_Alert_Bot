from forums.feed.feed import BaseFeed

class JPFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("일본 공식 사이트에서 새로운 글이 발견되었습니다.")\
        .set_server("jp")