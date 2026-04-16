class HashMap:
    def __init__(self):
        self.map = {}

    def insert(self, key, value):
        self.map[key] = value

    def search(self, key):
        if key in self.map:
            return self.map[key]
        return None

    def delete(self, key):
        if key in self.map:
            del self.map[key]