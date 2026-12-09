class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        for num in nums:
            seen.add(num)


        seen = list(seen)
        seen.sort()
        highest = 0
        count = 1
            
        for i, num in enumerate(seen):
            print(num)
            if (num == seen[i-1] + 1 or num == seen[i-1] - 1) and i > 0:
                count += 1
            else:
                count = 1
            
            if count > highest:
                highest = count

        return(highest)
