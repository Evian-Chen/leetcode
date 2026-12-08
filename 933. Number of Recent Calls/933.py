class RecentCounter:

    def __init__(self):
        self.pings = []
        self.minind = 0
        

    def ping(self, t: int) -> int:
        self.pings.append(t)
        for p in self.pings[self.minind:]:
            if p >= t-3000:
                self.minind = self.pings.index(p)
                return len(self.pings[self.minind:])
        


# Your RecentCounter object will be instantiated and called as such:
# obj = RecentCounter()
# param_1 = obj.ping(t)
