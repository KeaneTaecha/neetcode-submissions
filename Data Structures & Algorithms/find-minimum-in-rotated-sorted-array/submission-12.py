class Solution:
    def findMin(self, nums: List[int]) -> int:
        L = 0
        R = len(nums) - 1
        min_num = None

        if nums[R] > nums[L]:
            return nums[L]

        while L <= R:
            mid = (L + R) // 2

            if nums[mid] < nums[R]:
                R = mid - 1
                if min_num is None or nums[mid] < min_num:
                    min_num = nums[mid]

            elif nums[mid] > nums[R]:
                L = mid + 1
            else:
                if min_num is None or nums[mid] < min_num:
                    min_num = nums[mid]
                break

        return min_num