class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        n = len(nums)
        total = nums[0]
        highest = total
        for i in range(1,n):
            if nums[i] <= nums[i-1]:
                total = nums[i]
            else:
                total += nums[i]
            highest = max(highest, total)
        return highest
