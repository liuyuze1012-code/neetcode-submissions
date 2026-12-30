# use hashmap to store key: values
# use a standard python list to store order
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.order = []
        

    def get(self, key: int) -> int:
        # if the key is not in cache return -1
        if key not in self.cache:
            return -1

        # update the order of the key
        self.order.remove(key)
        self.order.append(key)

        # return value corresponding to the key
        return self.cache[key]
        

    def put(self, key: int, value: int) -> None:
        # if the key is already in cache
        if key in self.cache:
            self.order.remove(key)

        # update or add new key: value
        self.cache[key] = value
        self.order.append(key)

        # check capacity limit
        if len(self.cache) > self.capacity:
            lru_key = self.order.pop(0)
            del self.cache[lru_key]

        
