class Solution:
    def isPathCrossing(self, path: str) -> bool:
        pos = [0,0]
        seen = set()
        seen.add((pos[0],pos[1]))
        for i in range(len(path)):
            if path[i] == "N":
                pos[1]+=1
            elif path[i] == "S":
                pos[1]-=1
            elif path[i] == "W":
                pos[0]-=1
            else:
                pos[0]+=1
            if (pos[0],pos[1]) in seen:
                return True
            print(pos)
            seen.add((pos[0],pos[1]))
        return False