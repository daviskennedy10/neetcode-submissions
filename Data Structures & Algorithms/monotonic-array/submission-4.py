class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc = dec = True
        for k in range(len(nums) - 1):
            if nums[k] > nums[k + 1]:
                inc = False
            if nums[k] < nums[k + 1]:
                dec = False
        return inc or dec