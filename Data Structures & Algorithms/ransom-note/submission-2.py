class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        if len(ransomNote) > len(magazine):
            return False
        ran_map = Counter(ransomNote)
        mag_map = Counter(magazine)

        for k,v in ran_map.items():
            if k not in mag_map:
                return False
            else:
                if ran_map[k] > mag_map[k]:
                    return False
        return True
       