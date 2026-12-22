class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        my_dict = {}
        for i, num in enumerate(nums): # allows index i to still be used
            diff = target - num
            if diff in my_dict:
                return [my_dict[diff], i]
            my_dict[num] = i

        