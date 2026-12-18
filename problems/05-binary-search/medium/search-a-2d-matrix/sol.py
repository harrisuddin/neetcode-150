class Solution:
    def searchMatrix(self, matrix, target):
        numRows = len(matrix)
        numCols = len(matrix[0])

        def getIndex(num) -> tuple[int, int]:
            row = (num // numCols)
            col = (num % numCols)
            return (row, col) 

        left = 0
        right = (numRows * numCols) - 1

        while left <= right:
            mid = (left + right) // 2
            row, col = getIndex(mid)
            elem = matrix[row][col]

            if elem == target:
                return True
            elif elem < target:
                left = mid + 1
            else:
                right = mid - 1

        return False
        
