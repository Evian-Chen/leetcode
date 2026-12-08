class TimeMap:

    def __init__(self):
        self.data = dict()
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.data.keys():
            self.data[key].append((timestamp, value))
        else:
            self.data[key] = [(timestamp, value)]
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.data.keys():
            return ""
        for t in list(reversed(self.data[key])):
            if t[0] <= timestamp:
                return t[1]
        return ""


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)
