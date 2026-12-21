class Solution:
    def findMin(self, nums: List[int]) -> int:
        L = 0
        R = len(nums) - 1
        min_num = nums[0] # any number confirmed to not be lower than the lowest in nums

        if nums[R] > nums[L]:
            return nums[L]

        while L <= R:
            mid = (L + R) // 2

            if nums[mid] <= nums[R]:
                R = mid - 1
                min_num = min(min_num, nums[mid])

            else:
                L = mid + 1
            # elif nums[mid] > nums[R]:
            #     L = mid + 1
            # else:
            #     min_num = min(min_num, nums[mid])
            #     break

        return min_num