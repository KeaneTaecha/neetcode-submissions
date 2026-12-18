class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L_index = 0
        R_index = len(nums) - 1

        while L_index <= R_index:
            mid_index = (R_index + L_index) // 2

            if nums[mid_index] > target:
                R_index = mid_index - 1
            elif nums[mid_index] < target:
                L_index = mid_index + 1
            else:
                return mid_index
        
        return -1