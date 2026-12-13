class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        dic = set(nums)
        ans = 0
        for el in nums:
            if el - 1 in dic:
                continue
            i = 1
            while el + 1 in dic:
                el += 1
                i += 1
            
            ans = max(ans,i)
        
        return ans