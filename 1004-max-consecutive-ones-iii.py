"""
1004. Max Consecutive Ones III - Medium
https://leetcode.com/problems/max-consecutive-ones-iii/
Pattern: Sliding Window (variable size)
Time: O(n)   Space: O(1)
"""


class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0
        zero_count = 0
        maximum = 0
        for right in range(len(nums)):
            if nums[right] == 0:          # новий елемент зайшов у вікно
                zero_count += 1
            while zero_count > k:         # вікно погане — стискаємо зліва
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            maximum = max(maximum, right - left + 1)   # вікно тепер допустиме
        return maximum


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestOnes([1,1,1,0,0,0,1,1,1,1,0], 2) == 6
    assert sol.longestOnes([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3) == 10
    print("all tests passed")