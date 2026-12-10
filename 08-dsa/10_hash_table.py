# 10_hash_table.py
# Topic: DSA - Hash Table with chaining
# This program builds a tiny hash table from scratch: keys are
# hashed to a bucket, and collisions are handled by a list
# (chaining) inside each bucket.

class HashTable:
    """A small hash table: put(key, value), get(key), delete(key)."""

    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(size)]

    def _hash(self, key):
        return sum(ord(ch) for ch in str(key)) % self.size

    def put(self, key, value):
        bucket = self.buckets[self._hash(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        bucket = self.buckets[self._hash(key)]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key):
        bucket = self.buckets[self._hash(key)]
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True
        return False


table = HashTable()
table.put("apple", 5)   # change these values to try your own input
table.put("banana", 7)
table.put("mango", 3)

print("apple ->", table.get("apple"))
print("banana ->", table.get("banana"))
print("orange ->", table.get("orange"))
print("Deleting mango:", table.delete("mango"))
print("mango after delete ->", table.get("mango"))

# Sample run:
#   $ python3 10_hash_table.py
#   Output:
#   apple -> 5
#   banana -> 7
#   orange -> None
#   Deleting mango: True
#   mango after delete -> None
