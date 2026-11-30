class ListNode:
    def __init__(self, key: int = -1, value: int = -1, next = None):
        self.key = key
        self.next = None
        self.value = value

class MyHashMap:
    def __init__(self):
        self.set = [ListNode() for i in range(1000)]
    
    def hash(self, key):
        return key % len(self.set)

    def put(self, key: int, value: int) -> None:
        curr = self.set[self.hash(key)]
        while curr.next:
            if curr.next.key == key:
                curr.next.value = value
                return
            curr = curr.next
        curr.next = ListNode(key, value)

    def get(self, key: int) -> int:
        curr = self.set[self.hash(key)]
        while curr.next:
            if curr.next.key == key:
                return curr.next.value
            curr = curr.next
        return -1
        
    def remove(self, key: int) -> None:
        curr = self.set[self.hash(key)]
        while curr and curr.next:
            if curr.next.key == key:
                curr.next = curr.next.next
                return
            curr = curr.next
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)