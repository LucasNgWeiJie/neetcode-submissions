class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # search through the first integer i of each row and find where matrix[i][0] < ans < matrix[i+1][0]
        ans = 0
        for i in range(len(matrix)-1):
            if matrix[i][0] < target and matrix[i+1][0] > target:
                ans = i
            elif matrix[i+1][0] < target:
                ans = i+1
            elif matrix[i][0] == target or matrix[i+1][0] == target:
                return True

        for x in matrix[ans]:
            if x == target: 
                return True

        return False
            

