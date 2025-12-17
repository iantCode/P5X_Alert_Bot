from forums.feed.feed import BaseFeed

class KRYoutubeFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("한국 공식 유튜브에서 새로운 글이 발견되었습니다.")\
        .set_server("kr")


class TWYoutubeFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("대만 공식 유튜브에서 새로운 글이 발견되었습니다.")\
        .set_server("tw")


class ENYoutubeFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("글로벌 공식 유튜브에서 새로운 글이 발견되었습니다.")\
        .set_server("en")


class JPYoutubeFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("일본 공식 유튜브에서 새로운 글이 발견되었습니다.")\
        .set_server("jp")


class SEAYoutubeFeed(BaseFeed):
    def __init__(self):
        super().__init__()
        self = self.set_comment("동남아 공식 유튜브에서 새로운 글이 발견되었습니다.")\
        .set_server("sea")