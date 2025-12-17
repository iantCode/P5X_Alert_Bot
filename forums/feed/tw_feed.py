from forums.feed.feed import BaseFeed

class TWFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("대만 공식 사이트에서 새로운 글이 발견되었습니다.")\
        .set_server("tw")