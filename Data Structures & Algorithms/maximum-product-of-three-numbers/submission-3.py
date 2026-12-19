class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        if nums[-1] < 0 or len(nums) == 3:
            return nums[-1] * nums[-2] * nums[-3]
        neg = nums[0] * nums[1] * nums[-1]
        pos = nums[-1] * nums[-2] * nums[-3]

        if neg > pos:
            return neg
        else:
            return pos
        