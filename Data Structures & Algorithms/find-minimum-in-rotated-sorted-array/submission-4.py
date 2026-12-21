class Solution:
    def findMin(self, nums: List[int]) -> int:
        L = 0
        R = len(nums) - 1
        count = 0
        stack = []

        if nums[R] > nums[L]:
            return nums[L]

        while L <= R:
            count += 1
            mid = (L + R) // 2

            if nums[mid] < nums[R]:
                R = mid - 1
                stack.append(nums[mid])
            elif nums[mid] > nums[R]:
                L = mid + 1
            else:
                stack.append(nums[mid])
                break

        return min(stack)