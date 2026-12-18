class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split()
        res = []
        for word in words:
            ans = word[::-1]
            res.append(ans)
        return " ".join(res)

