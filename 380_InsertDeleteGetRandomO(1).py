import random
class RandomizedSet:

    def __init__(self):
        self.vals = []
        self.idx = {}

    def insert(self, val: int) -> bool:
        if val in self.idx:
            return False
        else:
            self.vals.append(val)
            self.idx[val] = len(self.vals) - 1
            return True

    def remove(self, val: int) -> bool:
        if val in self.idx:
            idx = self.idx[val]
            self.vals[idx] = self.vals[-1]
            swapped = self.vals[idx]
            self.idx[swapped] = idx
            del self.idx[val]
            self.vals.pop()
            return True
        else:
            return False

    def getRandom(self) -> int:
        return random.choice(self.vals)


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()