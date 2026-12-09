class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = sorted(set(nums))
        highest = 0
        count = 0
            
        for i, num in enumerate(seen):
            if num == seen[i-1] + 1 and i > 0:
                count += 1
            else:
                count = 1
            
            if count > highest:
                highest = count

        return(highest)
