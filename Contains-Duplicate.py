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

# The above code exceeded the time limit and only passed 65/80 test cases. Since the time complexity of it is O(n^2), so when the input is very large it becomes slow.
# To fix it, I used set. The code is below:

class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        seen = set()
        for i in nums:
            if i in seen:
                return True
            else:
                seen.add(i)
        return False
