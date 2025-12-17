from forums.feed.tw_feed import TWFeed
    
class SEAFeed(TWFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("동남아시아 공식 사이트에서 새로운 글이 발견되었습니다.")\
        .set_server("sea")