class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        cookies = sum(s)
        if cookies >= sum(g):
            return min(len(g),len(s))
        
        sort_ppl = sorted(g)
        sort_c = sorted(s)
        count = 0
        i,j = 0,0
        while j < len(sort_c):
            if sort_c[j] >= sort_ppl[i]:
                count+=1
                i+=1
                j+=1
            else:
                j+=1
            
            
        return count
        