class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        

    def get(self, key: int) -> int:
        if key in self.cache.keys():
            v = self.cache[key]
            del self.cache[key]
            self.cache[key] = v
            return v
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache.keys():
            del self.cache[key]
            
        if len(self.cache) == self.capacity:
            del self.cache[next(iter(self.cache.keys()))]
        
        self.cache[key] = value
