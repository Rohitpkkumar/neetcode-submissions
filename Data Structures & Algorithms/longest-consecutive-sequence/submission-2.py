class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dic = set(nums)
        ans = 0
        for el in nums:
            if el - 1 in dic:
                continue
            i = 1
            while el + i in dic:
                i += 1
            
            ans = max(ans,i)
        
        return ans