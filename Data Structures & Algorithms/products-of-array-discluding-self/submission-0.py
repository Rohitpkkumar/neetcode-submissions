class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1]
        product = 1
        for el in nums:
            product *= el
            prefix.append(product)
        
        suffix = [0] * len(nums)
        product = 1
        i = len(nums) -1
        while i >= 0:
            product *= nums[i]
            suffix[i] = product
            i-=1
        suffix.append(1)

        for i, el in enumerate(nums):
            nums[i] = prefix[i] * suffix[i + 1]
        
        return nums
