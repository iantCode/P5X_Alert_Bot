class MD5Feed():
    server: str

    def __init__(self):
        super().__init__()
        self.server = ""
    
    def set_server(self, server: str):
        self.server = server
        return self
    
    def set_url(self, url: str):
        self.url = url
        return self
    
    def set_old_version(self, old_version: int):
        self.old_version = old_version
        return self
    
    def set_type(self, feed_type: str):
        self.feed_type = feed_type
        return self
    
    def set_line(self, line: str):
        self.line = line
        return self
    
    def __eq__(self, other):
        if not isinstance(other, MD5Feed):
            return False
        return self.url.split("/")[-1] == other.url.split("/")[-1] and self.server == other.server