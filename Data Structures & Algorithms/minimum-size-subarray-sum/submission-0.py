class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        L = 0
        total = 0
        min_length = len(nums) + 1
        
        for R in range(len(nums)):
            total += nums[R]
            while total >= target:
                min_length = min(R - L + 1, min_length)
                total -= nums[L]
                L += 1
            
        if min_length == len(nums) + 1:
            return 0
        else:
            return min_length