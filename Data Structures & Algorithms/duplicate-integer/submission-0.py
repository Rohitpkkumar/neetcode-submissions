class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dic = set()
        for el in nums:
            if el in dic:
                return True
            dic.add(el)
        return False