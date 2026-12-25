class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        mapping = Counter(chars)
        res = 0
        for word in words:
            mapper = Counter(chars)
            print(mapper)
            inside = True
            for letter in word:
                if letter not in mapper:
                    inside = False
                    break

                mapper[letter] -=1
                if mapper[letter] == -1:
                    inside = False
                    break
            if inside:
                print(word)
                res += len(word)
        return res