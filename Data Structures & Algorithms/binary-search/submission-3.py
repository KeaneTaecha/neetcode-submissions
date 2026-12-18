class Solution:
    def search(self, nums: List[int], target: int) -> int:
        L_index = 0
        R_index = len(nums) - 1

        while L_index <= R_index:
            mid_index = (R_index + L_index) // 2
            print("mid: ", mid_index)
            print("L: ", L_index)
            print("R: ", R_index)

            if nums[mid_index] > target:
                R_index = mid_index - 1
            elif nums[mid_index] < target:
                L_index = mid_index + 1
            else:
                return mid_index
        
        # if nums[L_index] == target:
        #     return L_index
        # else:
        return -1