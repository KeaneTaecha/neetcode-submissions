# class Solution:
#     def search(self, nums: List[int], target: int) -> int:
#         L = 0
#         R = len(nums) - 1
#         min_index = 0

#         while L <= R:
#             mid = (L + R) // 2
#             if nums[mid] <= nums[R]:
#                 if nums[min_index] > nums[mid]:
#                     min_index = mid
#                 R = mid - 1
#             else:
#                 L = mid + 1

#         search_1 = self.binarySearch(nums, target, 0, min_index - 1)
#         if search_1 != -1:
#             return(search_1)
#         return(self.binarySearch(nums, target, min_index, len(nums) - 1))
                
#     def binarySearch(self, nums: list[int], target: int, L: int, R: int):

#         while L <= R:
#             mid = (L + R) // 2

#             if nums[mid] > target:
#                 R = mid - 1
#             elif nums[mid] < target:
#                 L = mid + 1
#             else:
#                 return mid
#         return -1

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L, R = 0, len(nums) - 1

        while L <= R:
            mid = (L + R) // 2
            if nums[mid] == target:
                return mid

            if nums[mid] > nums[R]:                  # left half is sorted
                if nums[L] <= target < nums[mid]:
                    R = mid - 1
                else:
                    L = mid + 1
            else:                                    # right half is sorted
                if nums[mid] < target <= nums[R]:
                    L = mid + 1
                else:
                    R = mid - 1

        return -1