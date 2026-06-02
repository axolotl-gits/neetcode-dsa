class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        beg = 0
        end = m - 1
        row_idx = -1

        # Find the correct row
        while beg <= end:
            mid = (beg + end) // 2
            if matrix[mid][0] <= target <= matrix[mid][-1]:
                row_idx = mid
                break
            elif matrix[mid][0] > target:
                end = mid - 1
            else:
                beg = mid + 1
        
        # If no row found, return False
        if row_idx == -1:
            return False
        
        # Binary search in the found row
        beg = 0
        end = n - 1
        
        while beg <= end:
            mid = (beg + end) // 2
            if matrix[row_idx][mid] == target:
                return True
            elif matrix[row_idx][mid] < target:
                beg = mid + 1
            else:
                end = mid - 1
        
        return False
