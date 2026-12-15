class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []  # indices of days still waiting for a warmer day

        for i, temp in enumerate(temperatures):
            # today is warmer than the days waiting on the stack → they're answered
            while stack and temperatures[stack[-1]] < temp:
                prev = stack.pop()
                result[prev] = i - prev
            stack.append(i)

        return result



# class Solution:
#     def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
#         stack = []
#         output = []
#         for i, temp in enumerate(temperatures):
#             if temp <= temperatures[i - 1] or i == 0:
#                 stack.append(temp)
            
#             else:
#                 for num in stack:
#                     if num < temp
#                         stack.pop()
                        
            