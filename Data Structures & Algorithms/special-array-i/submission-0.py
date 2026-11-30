class Solution:
    def isArraySpecial(self, nums: List[int]) -> bool:
        prev = nums[0]
        if len(nums) == 1:
            return True
        for i in range(1,len(nums)):
            if nums[i] % 2 == 0 and prev % 2 == 0:
                return False
            elif nums[i] % 2 != 0 and prev % 2 != 0:
                return False
            prev = nums[i]
        return True
