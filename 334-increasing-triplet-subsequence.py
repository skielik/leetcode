"""
334. Increasing Triplet Subsequence - Medium
https://leetcode.com/problems/increasing-triplet-subsequence/
Pattern: Prefix Min / Suffix Max
Time: O(n)   Space: O(n)
"""


class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        minList = [0] * len(nums)
        maxList = [0] * len(nums)
        minList[0] = float('inf')
        maxList[len(nums)-1] = float('-inf')
        for i in range(1,len(nums)):
            minList[i] = min(nums[i-1], minList[i-1])
            maxList[-(i+1)] = max(nums[-i], maxList[-i])
        for i in range(1, len(nums)-1):
            if nums[i] > minList[i] and nums[i] < maxList[i]:
                return True

        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.increasingTriplet([1,2,3,4,5]) == True
    assert sol.increasingTriplet([5,4,3,2,1]) == False
    assert sol.increasingTriplet([2,1,5,0,4,6]) == True
    assert sol.increasingTriplet([1]) == False
    assert sol.increasingTriplet([1,1,1]) == False
    assert sol.increasingTriplet([20,100,10,12,5,13]) == True
    print("all tests passed")