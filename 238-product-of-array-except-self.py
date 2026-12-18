"""
238. Product of Array Except Self - Medium
https://leetcode.com/problems/product-of-array-except-self/
Pattern: Prefix / Suffix Products
Time: O(n)   Space: O(n)
"""


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prefixes = []
        suffixes = []
        result = []
        for i in range(len(nums)):
            if i:
                prefixes.append(nums[i-1] * prefixes[i-1])
                suffixes.append(nums[-i] * suffixes[i-1])
            else:
                prefixes.append(1)
                suffixes.append(1)
        for i in range(len(nums)):
            result.append(prefixes[i] * suffixes[-(i+1)])
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sol.productExceptSelf([1,2,3,4]) == [24,12,8,6]
    assert sol.productExceptSelf([-1,1,0,-3,3]) == [0,0,9,0,0]
    assert sol.productExceptSelf([2,3]) == [3,2]
    assert sol.productExceptSelf([0,0]) == [0,0]
    print("all tests passed")