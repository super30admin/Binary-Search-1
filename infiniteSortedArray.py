
# Approach:
# Since we don't know the size of the array, I start with a small range.
# I keep doubling the right index until the target falls within the range.
# Once I have the range, I use binary search to find the target.

class Solution:
    def search(self, reader: 'ArrayReader', target: int) -> int:

        left = 0
        right = 1

        while reader.get(right) < target:
            left = right
            right = right * 2

        while left <= right:
            mid = (left + right) // 2
            value = reader.get(mid)

            if value == target:
                return mid

            elif value < target:
                left = mid + 1

            else:
                right = mid - 1

        return -1


# Time Complexity: O(log p)
# Space Complexity: O(1)
