class Solution:
    def maximumPopulation(self, logs: List[List[int]]) -> int:
        use = []
        for i in range(len(logs)):
            for j in range(len(logs[0])):
                use.append(logs[i][j])
        ans = []
        res = 0
        final = {}


        for i in range(len(use)):
            count = 0
            year = use[i]

            for birth,death in logs:
                if birth <= year  and year < death:
                    count+=1
    
            final[year] = count
        shortest = list(sorted(final.items(), key=lambda x:(x[1], -x[0]), reverse=True))
        return shortest[0][0]
