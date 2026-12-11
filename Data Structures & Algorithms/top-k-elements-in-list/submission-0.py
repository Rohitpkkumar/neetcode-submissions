class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        dic = {}
        for el in nums:
            dic[el] = dic.get(el,0) + 1
        
        ans = sorted(dic, key=dic.get, reverse = True)

        return ans[:k]