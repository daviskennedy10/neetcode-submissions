class Solution:
    def maxProductDifference(self, nums: List[int]) -> int:
        nums.sort()
        highest = nums[-1] * nums[-2]
        lowest = nums[1] * nums[0]
        return highest - lowest