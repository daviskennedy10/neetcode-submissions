class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        res = []
        mapper = {}
        use = sorted(arr)
        instead = 1
        for i in range(len(use)):
            if use[i] in mapper:
                continue
            mapper[use[i]] = instead
            instead +=1

        for j in range(len(arr)):
            res.append(mapper[arr[j]])
        return res
        
