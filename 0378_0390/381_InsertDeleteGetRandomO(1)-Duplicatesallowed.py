from collections import defaultdict
import random
class RandomizedCollection:

    def __init__(self):
        self.vals = []
        self.idxs = defaultdict(list)

    def insert(self, val: int) -> bool:
        if self.idxs[val]:
            self.vals.append(val)
            idx = len(self.vals) - 1
            self.idxs[val].append(idx)
            return False
        else:
            self.vals.append(val)
            idx = len(self.vals) - 1
            self.idxs[val].append(idx)
            return True

    def remove(self, val: int) -> bool:
        if len(self.idxs[val]) > 0:
            lidx = self.idxs[val].pop()
            if lidx == len(self.vals) - 1:
                self.vals.pop()
                if not self.idxs[val]:
                    del self.idxs[val]
            else:
                r = self.vals[-1]
                ridx = self.idxs[r].pop()
                print(val, lidx, self.vals, self.idxs)
                self.vals[lidx] = r
                self.vals.pop()
                self.idxs[r].append(lidx)
                if not self.idxs[r]:
                    del self.idxs[r]
            return True
        else:
            del self.idxs[val]
            return False

    def getRandom(self) -> int:
        return random.choice(self.vals)


# Your RandomizedCollection object will be instantiated and called as such:
# obj = RandomizedCollection()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()
