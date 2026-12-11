class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dic = {}
        for i, el in enumerate(nums):
            if target - el in dic:
                return [dic[target - el], i]
            dic[el] = i
        
