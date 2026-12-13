class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        print(s)
        alphanumeric = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890"

        left = 0
        right = len(s)-1

        while left < right:
            if s[left] not in alphanumeric:
                left += 1
                continue
                
            if s[right] not in alphanumeric:
                right -= 1
                continue
            
            print(s[left], s[right])
            if s[left] != s[right]:
                return False
            
            left += 1
            right -= 1

        return True