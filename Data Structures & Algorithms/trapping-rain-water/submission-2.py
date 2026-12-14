class Solution:
    def trap(self, height: List[int]) -> int:
        abs_max = max(height)
        abs_sum = sum(height)
        total = abs_max * len(height) - abs_sum

        l = 0
        r = len(height) - 1
        l_max = height[l]
        r_max = height[r]

        while True:
            if l_max < abs_max:
                l_max = max(l_max, height[l])
                empty = abs_max - l_max
                total -= empty
                l += 1
            if r_max < abs_max:
                r_max = max(r_max, height[r])
                empty = abs_max - r_max
                total -= empty
                r -= 1
            if abs_max == l_max == r_max:
                return total