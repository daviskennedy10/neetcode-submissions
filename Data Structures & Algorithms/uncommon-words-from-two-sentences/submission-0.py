class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        pass
        s1_words = s1.split(" ")
        s2_words = s2.split(" ")
        s1_map = Counter(s1_words)
        s2_map = Counter(s2_words)
        res = []
        for k,v in s1_map.items():
            if v > 1:
                continue

            if k not in s2_map:
                res.append(k)
        
        for k,v in s2_map.items():
            if v > 1:
                continue
            if k not in s1_map:
                res.append(k)
        return res
