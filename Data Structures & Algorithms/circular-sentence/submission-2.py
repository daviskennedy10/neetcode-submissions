class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        splitted = sentence.split()
        n = len(splitted)
        if n == 1:
            return sentence[0] == sentence[-1]
        
        for i in range(1,len(splitted)):
            if splitted[i-1][-1] != splitted[i][0]:
                return False 
        
        return splitted[0][0] == splitted[-1][-1]


