class Solution:
    def trap(self, height: List[int]) -> int:
        ans = 0
        i = 0
        while i < len(height)-1:
            if height[i] == 0:
                i += 1
                continue
            area = 0
            bul = False
            j = i + 1
            while j < len(height):
                if height[j] >= height[i]:
                    bul = True
                    area = height[i] * (j - i - 1)
                    break
                j += 1
            if not bul:
                height[i:] = height[i:][::-1]
            elif area > 0:
                for k in range(i+1,j):
                    area -= height[k]
                i = j
                ans += area
            else:
                i += 1
        
        return ans