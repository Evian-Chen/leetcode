from collections import deque, defaultdict
import bisect
class Router:

    def __init__(self, memoryLimit: int):
        self.memoryLimit = memoryLimit
        self.packets = deque(list([]))
        self.times = defaultdict(list)
        self.startInd = defaultdict(int)
        self.seen = set()
        

    def addPacket(self, source: int, destination: int, timestamp: int) -> bool:
        if (source, destination, timestamp) in self.seen:
            return False

        if len(self.packets) == self.memoryLimit:
            t = self.packets.popleft()
            self.startInd[t[1]] += 1
            self.seen.remove((t[0], t[1], t[2]))
        
        self.packets.append([source, destination, timestamp])
        self.times[destination].append(timestamp)
        self.seen.add((source, destination, timestamp))
        return True
        

    def forwardPacket(self) -> List[int]:
        if len(self.packets) == 0:
            return []
        t = self.packets.popleft()
        self.startInd[t[1]] += 1
        self.seen.remove((t[0], t[1], t[2]))
        return t
        

    def getCount(self, destination: int, startTime: int, endTime: int) -> int:
        if len(self.times[destination]) == self.startInd[destination]: return 0
        startind = self.startInd[destination]
        left = bisect.bisect_left(self.times[destination], startTime, lo=startind)
        right = bisect.bisect_right(self.times[destination], endTime, lo=startind)
        return right-left



# Your Router object will be instantiated and called as such:
# obj = Router(memoryLimit)
# param_1 = obj.addPacket(source,destination,timestamp)
# param_2 = obj.forwardPacket()
# param_3 = obj.getCount(destination,startTime,endTime)
