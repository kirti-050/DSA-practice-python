# Leetcode question 217
"""
Given an integer array nums, return true if any value appears at least twice in the array, and return false if every element is distinct.
"""

# Solution

class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] == nums[j]:
                    return True
        return False
