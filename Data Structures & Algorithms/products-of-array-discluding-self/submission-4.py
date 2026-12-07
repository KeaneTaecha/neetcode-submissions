class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        prefix_prod = []
        prod = 1
        for num in nums:
            prod *= num
            prefix_prod.append(prod)

        prod = 1
        suffix_prod = []
        for num in reversed(nums):
            prod *= num
            suffix_prod.append(prod)
        suffix_prod.reverse()

        output = []
        nums_size = len(nums)
        # product_exc = 0
        for i in range(len(nums)):
            if i == 0:
                product_exc = suffix_prod[i + 1]
            
            elif i == (nums_size - 1):
                product_exc = prefix_prod[i - 1]
            
            else:
                product_exc = prefix_prod[i - 1] * suffix_prod[i + 1]
            
            output.append(product_exc)

        return(output)