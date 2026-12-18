"""
1493. Longest Subarray of 1's After Deleting One Element - Medium
https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/
Pattern: Sliding Window (variable size)
Time: O(n)   Space: O(1)
"""


class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zero_count = 0
        maximum = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zero_count += 1
            while zero_count > 1:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            maximum = max(maximum, right - left)
        return maximum


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestSubarray([1,1,0,1]) == 3
    assert sol.longestSubarray([0,1,1,1,0,1,1,0,1]) == 5
    assert sol.longestSubarray([1,1,1]) == 2
    print("all tests passed")