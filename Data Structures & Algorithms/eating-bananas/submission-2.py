from math import ceil

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        stack = []
        L = 1
        R = max(piles)
        
        while L <= R:
            mid = (R + L) // 2
            eating_time = self.calculateEatingTime(piles, mid)

            if h >= eating_time:
                R = mid - 1
                stack.append(mid)
            elif h < eating_time:
                L = mid + 1
            # else:
            #     return mid
        if stack:
            print("test")
            print(stack)
            return min(stack)
        else:
            return -1
        

    def calculateEatingTime(self, piles: List[int], x: int):
        total_time = 0
        for pile in piles:
            total_time += math.ceil(pile/x)

        return total_time
