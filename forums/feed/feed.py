from const.enums import GameRegion

class BaseFeed:
    title: str
    url: str
    image_url: str | None
    comment: str
    description: str | None
    server: GameRegion

    def __init__(self):
        self.title = ""
        self.url = ""
        self.image_url = None
        self.comment = ""
        self.description = None
        self.server = GameRegion.KR
        
    def set_title(self, title: str):
        self.title = title
        return self
    
    def set_url(self, url: str):
        self.url = url
        return self
    
    def set_image_url(self, image_url: str | None):
        self.image_url = image_url
        return self
    
    def set_comment(self, comment: str):
        self.comment = comment
        return self
    
    def set_description(self, description: str | None):
        self.description = description
        return self
    
    def set_server(self, server: str):
        self.server = GameRegion.from_str(server)
        return self

    def __repr__(self):
        return f"[{self.__class__.__name__}] Title: {self.title}, URL: {self.url}, Image URL: {self.image_url}, Description: {self.comment}"

    def __eq__(self, other):
        if not isinstance(other, BaseFeed):
            return False
        return self.title == other.title and self.url == other.url and self.image_url == other.image_url and self.comment == other.comment