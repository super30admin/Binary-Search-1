
# Approach:
# I used binary search to search through the matrix.
# I treated the matrix like a single sorted array and calculated the row and column from the middle index.
# If the target is found, I return True; otherwise, I return False.

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        rows = len(matrix)
        cols = len(matrix[0])

        left = 0
        right = rows * cols - 1

        while left <= right:
            mid = (left + right) // 2

            row = mid // cols
            col = mid % cols

            if matrix[row][col] == target:
                return True

            elif matrix[row][col] < target:
                left = mid + 1

            else:
                right = mid - 1

        return False


# Time Complexity: O(log(m * n))
# Space Complexity: O(1)
