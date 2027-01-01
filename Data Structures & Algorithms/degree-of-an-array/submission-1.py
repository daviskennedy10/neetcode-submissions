class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
        checker = defaultdict(list)
        for i in range(len(nums)):
            checker[nums[i]].append(i)

        use = sorted(checker.items(), key=lambda x:len(x[1]), reverse=True)

        first = len(use[0][1])
        best = float("inf")

        for k,v in use:
            if len(v) < first:
                break
            
            best = min(best, (v[-1] - v[0] +1))
        
        return best


