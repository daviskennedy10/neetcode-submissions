class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        count = 1
        res = [1]
        while count <= rowIndex:
            ans = []
            for i in range(len(res)-1):
                ans.append(res[i]+res[i+1])
            res = [1] + ans + [1]
            count +=1
        return res
