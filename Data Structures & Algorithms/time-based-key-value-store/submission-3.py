class TimeMap:

    def __init__(self):
        # different timestamps for the keys
        self.store = defaultdict(list) # key is a name : list(tuples)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value,timestamp))


    def get(self, key: str, timestamp: int) -> str:
        res = ""
        values = self.store[key]

        l,r = 0, len(values) - 1

        while l <= r:
            m = (l+r) // 2
            value,t = values[m]
            if t <= timestamp:
                res = value
                l = m + 1
            else:
                # if t > timestamp:
                r = m - 1
        return res



