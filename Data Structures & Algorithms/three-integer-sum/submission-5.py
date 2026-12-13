class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        i = 0
        ans = []
        print(nums)
        while i < n-2:
            if i > 0 and nums[i] == nums[i - 1]:
                i += 1
                continue
            target = -nums[i]
            dic = set()
            left = i + 1
            right = n - 1
            while left < right:
                if nums[left] + nums[right] == target:
                    ans.append([nums[i], nums[right], nums[left]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif nums[left] + nums[right] > target:
                    right -= 1
                else:
                    left += 1
            i += 1
        return ans