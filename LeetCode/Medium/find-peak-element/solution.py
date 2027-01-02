class Solution(object):
    def findPeakElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        left = 0
        right = len(nums) - 1

        while left < right:
            i = (left + right) // 2

            if nums[i] < nums[i + 1]:
                left = i + 1
            else:
                right = i

        return left
