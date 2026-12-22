class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # 2 ptrs convering
        ptr1 = 0
        ptr2 = len(numbers)-1
        while ptr1 < ptr2:
            add = numbers[ptr1] + numbers[ptr2]
            if add == target:
                return [ptr1+1, ptr2+1]
            elif add > target:
                ptr2 -= 1
            else: 
                ptr1 += 1
        return [0, 0]
        