class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0] * len(temperatures)
        for i, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                poped = stack[-1]
                stack.pop()
                output[poped] = i - poped

            stack.append(i)

        return output
            
                        
            