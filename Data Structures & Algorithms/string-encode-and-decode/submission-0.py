class Solution:

    def encode(self, strs: List[str]) -> str:
        s1 = ""
        for i in strs:
            s1 += str(len(i)) + "#" + i
        return s1

    def decode(self, s: str) -> List[str]:
        res, i = [], 0
        while i < len(s):
            j = s.find('#', i)
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        return res