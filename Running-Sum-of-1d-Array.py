# Leetcode question 1480
"""
Given an array nums. We define a running sum of an array as runningSum[i] = sum(nums[0]…nums[i]).

Return the running sum of nums.
"""

# Solution

class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        runningSum = []
        total = 0
        for i in nums:
            total = total + i
            runningSum.append(total)
        return runningSum
