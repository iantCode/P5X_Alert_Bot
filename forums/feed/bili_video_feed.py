from forums.feed.feed import BaseFeed

class BiliVideoFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("빌리빌리 영상에서 새로운 글이 발견되었습니다.")\
        .set_server("cn")