class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if len(s) == len(t):
        #     s1 = set(s)
        #     t1 = set(t)
        #     for i in s1:
        #         if i not in t1:
        #             return False
        #             break
        #     else:
        #         return True
        # else:
        #     return False

        if sorted(s) == sorted(t):
            return True
        else:
            return False

        