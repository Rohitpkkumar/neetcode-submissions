class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dic = {}
        for el in strs:
            s = "".join(sorted(el))
            if s in dic:
                dic[s].append(el)
            else:
                dic[s] = [el]
        return list(dic.values())