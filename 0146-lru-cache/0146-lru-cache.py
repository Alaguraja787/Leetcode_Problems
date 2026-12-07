class Node:
    def __init__(self,key=0,value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}

        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head



    def remove(self,node):
        prevnode = node.prev
        nextnode = node.next

        prevnode.next = nextnode 
        nextnode.prev = prevnode

    def insert(self, node):
        nextnode = self.head.next

        self.head.next = node
        node.prev = self.head
        node.next = nextnode
        nextnode.prev = node
        

        

    def get(self, key: int) -> int:
        if (key not in self.cache):
            return -1
        node = self.cache[key]
        self.remove(node)
        self.insert(node)
        return node.value

        

    def put(self, key: int, value: int) -> None:
        if (key in self.cache):
            self.remove(self.cache[key])

        node = Node(key,value)
        self.cache[key] = node
        self.insert(node)

        if (len(self.cache) > self.capacity):
            lru_node = self.tail.prev

            self.remove(lru_node)
            del self.cache[lru_node.key]


        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)