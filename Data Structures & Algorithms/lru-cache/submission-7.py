# to address the limitations of the previous solution, we will replace the order list by using double linkedlist
# each node store key, value, prev, and nxt node
# we can locate the key using O(1) using dict
# we can remove node using O(1) using linked list

class ListNode:

    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.left = ListNode(0, 0)
        self.right = ListNode(0, 0)

        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:
        # check if key exists in cache
        if key not in self.cache:
            return -1

        node = self.cache[key]
        # update the order, move the node to the end of the linkedlist
        self.remove(node)
        self.insert_at_end(node)

        # return the value
        return node.value

    def put(self, key: int, value: int) -> None:
        # if key exists in cache, remove the node in linkedlist
        if key in self.cache:
            self.remove(self.cache[key])

        node = ListNode(key, value)
        # add key-value to cache or update key-value
        self.cache[key] = node

        # add the node to the end of the linkedlist
        self.insert_at_end(node)

        # if capacity exceeds, delete the first node
        if len(self.cache) > self.capacity:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
    
    #-------helper functions--------
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def insert_at_end(self, node):
        node.prev = self.right.prev
        node.next = self.right

        self.right.prev.next = node
        self.right.prev = node






        
