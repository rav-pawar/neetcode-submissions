class MyHashSet:
    def __init__(self):
        # bucket array
        self.buckets = [[] for _ in range(1000)]
    def _hash(self, key:int) -> int:
        return key%1000

    def add(self, key: int) -> None:
        bucket = self._hash(key)
        values = self.buckets[bucket]
        if key in values:
            return
        else:
            values.append(key)

    def remove(self, key: int) -> None:
        if key in self.buckets[key%1000]:
            self.buckets[key%1000].remove(key)
        

    def contains(self, key: int) -> bool:
        if key in self.buckets[key%1000]:
            return True
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)