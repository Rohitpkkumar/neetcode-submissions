class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        ans = 0
        dic = {}
        i = 0
        j = 0
        while j < len(s):
            if s[j] in dic and dic[s[j]] >= i:
                i = dic[s[j]] + 1
            ans = max(ans, j - i + 1)
            dic[s[j]] = j
            j += 1
        
        return ans