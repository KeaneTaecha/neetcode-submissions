class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        last_index = len(nums) - 1
        output = []

        for index, num in enumerate(nums):
            
            if index != 0 and num == nums[index - 1]:
                continue

            target = -1 * num
            L = index + 1
            R = last_index

            while L < R:
                sum_LR = nums[L] + nums[R]

                if L == index or sum_LR < target:
                    L += 1
                elif R == index  or sum_LR > target:
                    R == index + 1
                    R -= 1
                else:
                    numbers = [nums[L], nums[R], num]
                    # numbers.sort()
                    # if numbers not in output:

                    output.append(numbers)
                
                    L += 1
                    R -= 1
                    while L < R and nums[L] == nums[L - 1]:   # skip dup L
                        L += 1
                    while L < R and nums[R] == nums[R + 1]:   # skip dup R
                        R -= 1

        return(output)