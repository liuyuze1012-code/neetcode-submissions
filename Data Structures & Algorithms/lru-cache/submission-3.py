# use hashmap to store key: values
# use a standard python list to store order
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.order = []
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        self.order.remove(key)
        self.order.append(key)

        return self.cache[key]
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.order.remove(key)
        
        self.cache[key] = value
        self.order.append(key)

        if len(self.cache) > self.capacity:
            lru_key = self.order.pop(0)
            del self.cache[lru_key]

        
