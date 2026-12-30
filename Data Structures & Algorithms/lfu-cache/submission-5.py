# create a fist hashmap that holds key: node (key, value, freq)
# another freq hashmap that holds frequency: doublylinkedlist
from collections import defaultdict

class ListNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.freq = 1
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.left = ListNode(0 , 0)
        self.right = ListNode(0, 0)

        self.left.next = self.right
        self.right.prev = self.left
    
    # ------supporting functions------
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def insert_at_end(self, node):
        node.prev = self.right.prev
        node.next = self.right

        self.right.prev.next = node
        self.right.prev = node

    # ------ useful functions
    def is_empty(self):
        return self.left.next is self.right

    def remove_first(self):
        node = self.left.next
        self.remove(node)
        return node

class LFUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        
        self.cache = {}
        self.freq_map = {}

        self.min_freq = 0

    # ------ helper function ------
    def update_frequency(self, node):
        old_freq = node.freq

        # Remove from the current frequency list
        self.freq_map[old_freq].remove(node)

        # check if old frequency list is empty
        if self.freq_map[old_freq].is_empty():
            del self.freq_map[old_freq]

            if self.min_freq == old_freq:
                self.min_freq += 1

        node.freq += 1

        # create a new frequency list
        if node.freq not in self.freq_map:
            self.freq_map[node.freq] = DoublyLinkedList()
        
        self.freq_map[node.freq].insert_at_end(node)
        
    def get(self, key: int) -> int:
        # if key in cache return -1
        if key not in self.cache:
            return -1

        # get the node in linkedlist
        node = self.cache[key]

        # update its freq
        self.update_frequency(node)

        # return the node's value
        return node.value
        

    def put(self, key: int, value: int) -> None:
        # if capacity is 0
        if self.capacity == 0:
            return 

        # if key is present
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self.update_frequency(node)
            return

        # if over capacity limit
        if len(self.cache) == self.capacity:
            lfu_list = self.freq_map[self.min_freq]
            lfu_node = lfu_list.remove_first()
            del self.cache[lfu_node.key]
            if lfu_list.is_empty():
                del self.freq_map[self.min_freq]
        
        # create new node
        node = ListNode(key, value)

        self.cache[key] = node
        if 1 not in self.freq_map:
            self.freq_map[1] = DoublyLinkedList()

        self.freq_map[1].insert_at_end(node)

        self.min_freq = 1




# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)