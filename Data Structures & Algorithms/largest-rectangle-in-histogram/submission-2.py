class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        L = [0] * len(heights)
        for i, height in enumerate(heights):
            while stack and height < heights[stack[-1]]:
                popped = stack.pop()
                L[popped] = i - popped
            stack.append(i)

        while stack:
            popped = stack.pop()
            L[popped] = len(heights) - popped
        

        R = [0] * len(heights)
        reverse_heights = list(reversed(heights))
        for i, height in enumerate(reverse_heights):
            while stack and height < reverse_heights[stack[-1]]:
                popped = stack.pop()
                R[popped] = i - popped
            stack.append(i)

        while stack:
            popped = stack.pop()
            R[popped] = len(reverse_heights) - popped

        R.reverse()

        result = []
        for i in range(len(R)):
            result.append((R[i] + L[i] - 1) * heights[i])

        return max(result)
        