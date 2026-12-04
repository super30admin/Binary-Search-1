
# Approach:
# I used binary search to find the target in the rotated array.
# At each step, I check which half of the array is sorted.
# Based on where the target falls, I move left or right to continue searching.

class Solution:
    def search(self, nums: List[int], target: int) -> int:

        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid

            if nums[left] <= nums[mid]:

                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            else:

                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


# Time Complexity: O(log n)
# Space Complexity: O(1)
