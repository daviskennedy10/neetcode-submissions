class Solution:
    def check(self, nums: List[int]) -> bool:
        s_nums = sorted(nums)
        for i in range(len(nums)):
            j = 0
            while j < len(nums) and s_nums[j] == nums[(j+i) % len(nums)]:
                j+=1
            if j == len(nums):
                return True
        return False

