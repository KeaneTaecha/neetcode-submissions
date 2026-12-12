class Solution:
    def maxArea(self, heights: List[int]) -> int:
        last_index = len(heights) - 1
        L = 0
        R = last_index
        max_area = 0
        
        while L < R:
            area = (R - L) * min(heights[L], heights[R])
            if heights[L] < heights[R]:
                L += 1

            elif heights[R] < heights[L]:
                R -= 1
            
            else:
                L += 1
                R -= 1

            if max_area < area:
                max_area = area

        
        return max_area