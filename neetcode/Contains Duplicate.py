"""Given an integer array nums, return true if any value appears more than once in the array, otherwise return false."""


class Solution:
    def hasDuplicate(self, nums: [int]) -> bool:
        i = 1
        nums.sort()
        while i < (len(nums)):
            if nums[i] == nums[i-1]:
                return True
            i += 1
        return False

#O(nlogn) time
#O(1) space