from collections import defaultdict
import heapq
class StockPrice:

    def __init__(self):
        self.records = defaultdict(int)
        self.time = 0
        self.maximun = list()
        self.minimun = list()
        

    def update(self, timestamp: int, price: int) -> None:
        self.records[timestamp] = price
        if timestamp > self.time:
            self.time = timestamp

        heapq.heappush(self.minimun, (price, timestamp))
        heapq.heappush_max(self.maximun, (price, timestamp))

    def current(self) -> int:
        return self.records[self.time]

    def maximum(self) -> int:
        maxi = None
        while len(self.maximun) != 0:
            maxi = self.maximun[0]
            if maxi[0] == self.records[maxi[1]]:
                return maxi[0]
            heapq.heappop_max(self.maximun)

    def minimum(self) -> int:
        mini = None
        while len(self.minimun) != 0:
            mini = self.minimun[0]
            if mini[0] == self.records[mini[1]]:
                return mini[0]
            heapq.heappop(self.minimun)
        


# Your StockPrice object will be instantiated and called as such:
# obj = StockPrice()
# obj.update(timestamp,price)
# param_2 = obj.current()
# param_3 = obj.maximum()
# param_4 = obj.minimum()
