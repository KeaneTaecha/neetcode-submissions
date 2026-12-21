class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L = 0
        R = len(nums) - 1
        min_index = 0

        while L <= R:
            mid = (L + R) // 2
            
            if nums[mid] <= nums[R]:
                if nums[min_index] > nums[mid]:
                    min_index = mid
                R = mid - 1
            else:
                L = mid + 1

        # if < target < nums[min_index]:
        #     return(self.binarySearch(nums, target, 0, min_index - 1))
        # return(self.binarySearch(nums, target, min_index, len(nums) - 1))
        if nums[min_index] <= target <= nums[-1]:
            return self.binarySearch(nums, target, min_index, len(nums) - 1)
        return self.binarySearch(nums, target, 0, min_index - 1)
        
    def binarySearch(self, nums: list[int], target: int, L: int, R: int):
        while L <= R:
            mid = (L + R) // 2

            if nums[mid] > target:
                R = mid - 1
            elif nums[mid] < target:
                L = mid + 1
            else:
                return mid
        return -1