class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        last_index = len(nums) - 1
        output = []
        
        print("nums: ", nums)

        for index, num in enumerate(nums):
            target = -1 * num
            L = 0
            R = last_index
            print("Target: ", target)

            while L < R:
                sum_LR = nums[L] + nums[R]
                if L == index or sum_LR < target:
                    L += 1
                elif R == index or sum_LR > target:
                    R -= 1
                else:
                    numbers = [nums[L], nums[R], num]
                    numbers.sort()
                    if numbers not in output:
                        output.append(numbers)
                    L += 1
                    R -= 1

            print("Output: ", output)

        return(output)