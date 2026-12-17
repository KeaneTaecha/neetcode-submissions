# class Solution:
#     def largestRectangleArea(self, heights: List[int]) -> int:
#         stack = []
        
#         ## R_width
#         R_width = [0] * len(heights)
#         for i, height in enumerate(heights):
#             while stack and height < heights[stack[-1]]:
#                 popped = stack.pop()
#                 R_width[popped] = i - popped
#             stack.append(i)

#         while stack:
#             popped = stack.pop()
#             R_width[popped] = len(heights) - popped
        
#         ## L_width
#         L_width = [0] * len(heights)
#         reverse_heights = list(reversed(heights))
#         for i, height in enumerate(reverse_heights):
#             while stack and height < reverse_heights[stack[-1]]:
#                 popped = stack.pop()
#                 L_width[popped] = i - popped
#             stack.append(i)

#         while stack:
#             popped = stack.pop()
#             L_width[popped] = len(reverse_heights) - popped

#         L_width.reverse()

#         # Final calculations
#         max_value = 0
#         for i in range(len(R_width)):
#             result = (R_width[i] + L_width[i] - 1) * heights[i]
#             if result > max_value:
#                 max_value = result

#         return max_value


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []   # indices, heights increasing from bottom to top
        best = 0

        for i in range(len(heights) + 1):
            # pretend there's a bar of height 0 at the end to empty the stack
            h = heights[i] if i < len(heights) else 0

            while stack and h < heights[stack[-1]]:
                popped = stack.pop()
                left = stack[-1] if stack else -1   # nearest lower bar on the left
                width = i - left - 1                # i = nearest lower bar on the right
                best = max(best, heights[popped] * width)

            stack.append(i)

        return best
        