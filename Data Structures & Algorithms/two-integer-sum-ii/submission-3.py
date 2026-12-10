class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0
        j = len(numbers) - 1
        while (numbers[i] + numbers[j]) != target:
            sum_ij = numbers[i] + numbers[j]
            
            if sum_ij < target:
                i += 1
            elif sum_ij > target:
                j -= 1

        return([i + 1, j + 1])

        # L, R = 0, len(numbers) - 1
        # while L < R:
        #     if numbers[L] + numbers[R] > target:
        #         R -= 1
        #     elif numbers[L] + numbers[R] < target:
        #         L += 1
        #     else:
        #         return [L + 1, R + 1]
