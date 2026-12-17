class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        R_width = [0] * len(heights)
        for i, height in enumerate(heights):
            while stack and height < heights[stack[-1]]:
                popped = stack.pop()
                R_width[popped] = i - popped
            stack.append(i)

        while stack:
            popped = stack.pop()
            R_width[popped] = len(heights) - popped
        

        L_width = [0] * len(heights)
        reverse_heights = list(reversed(heights))
        for i, height in enumerate(reverse_heights):
            while stack and height < reverse_heights[stack[-1]]:
                popped = stack.pop()
                L_width[popped] = i - popped
            stack.append(i)

        while stack:
            popped = stack.pop()
            L_width[popped] = len(reverse_heights) - popped

        L_width.reverse()

        result = []
        for i in range(len(R_width)):
            result.append((R_width[i] + L_width[i] - 1) * heights[i])

        return max(result)
        