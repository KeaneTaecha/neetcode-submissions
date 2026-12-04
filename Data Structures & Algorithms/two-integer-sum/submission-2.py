class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # num_dict = {}
        
        # for i in range(len(nums)):
        #     num_dict[nums[i]] = i

        # for i in range(len(nums)):
        #     diff = target - nums[i]
            
        #     if diff in num_dict:
        #         if num_dict[diff] != i:
        #             return[i, num_dict[diff]]

        seen = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff], i]
            seen[num] = i
        return []