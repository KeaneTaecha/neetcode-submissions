class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        for num in nums:
            seen.add(num)


        seen = sorted(list(seen))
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
