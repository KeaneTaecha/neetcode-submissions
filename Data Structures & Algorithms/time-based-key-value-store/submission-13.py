class TimeMap:

    def __init__(self):
        self.timeMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.timeMap:
            self.timeMap[key] = []
        self.timeMap[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.timeMap:
            return ""

        L = 0
        R = len(self.timeMap[key]) - 1
        nearest_index = None

        if timestamp < self.timeMap[key][0][0]:
            return ""

        while L <= R:
            mid = (L + R) // 2
            
            if self.timeMap[key][mid][0] > timestamp:
                R = mid - 1
            elif self.timeMap[key][mid][0] < timestamp:
                L = mid + 1
                nearest_index = mid
            else:
                return self.timeMap[key][mid][1]
        
        # if nearest_index == None:
        #     return ""
        return self.timeMap[key][nearest_index][1]
