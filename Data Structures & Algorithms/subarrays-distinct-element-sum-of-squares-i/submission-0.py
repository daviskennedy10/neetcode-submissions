class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        distinct = set()

        for i in range(len(nums)):
            for j in range(i,len(nums)):
                distinct.add((i,j))
        total = 0
        for member in distinct:
            i,j = member
            use = set(nums[i:j+1])
            total += len(use) ** 2
        return total

