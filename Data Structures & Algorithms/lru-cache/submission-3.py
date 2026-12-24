class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.size = 0
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.cache = {}

    def remove(self, node):
        p = node.prev
        n = node.next
        p.next = n
        n.prev = p
        node.prev = None
        node.next = None
        self.size -=1
    
    def moveToFront(self, node):
        oldFront = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = oldFront
        oldFront.prev = node
        self.size+=1

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        ans = self.cache[key].val
        self.remove(self.cache[key])
        self.moveToFront(self.cache[key])
        return ans

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.remove(self.cache[key])
            self.moveToFront(self.cache[key])
            return
        if self.size==self.capacity:
            nodeToRemove = self.tail.prev
            keyToRemove = nodeToRemove.key
            self.remove(nodeToRemove)
            self.cache.pop(keyToRemove)
        node = Node(key, value)
        self.cache[key] = node
        self.moveToFront(node)
