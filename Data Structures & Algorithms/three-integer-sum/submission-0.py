class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        ans = []

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i-1]: # goes past duplicates
                continue
            left, right = i + 1, len(nums) - 1 # points after i

            while left < right:
                threeSum = num + nums[left] + nums[right]
                if threeSum > 0:
                    right -= 1
                elif threeSum < 0:
                    left += 1
                else:
                    ans.append([num, nums[left], nums[right]])
                    right -= 1
                    left += 1
                    # must go past duplicates on the left but ensure they dont converge
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
        return ans


