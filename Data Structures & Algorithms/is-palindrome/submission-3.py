class Solution:
    def isPalindrome(self, s: str) -> bool:
        # a = ""
        # if "".join(s.split()).islower() == False:
        #     l = ['!', "?", "@", "#", "$", "%", "^", "&", "*", "(", ")", "{", "}", "`", " ", ",", "'"]
        #     for i in l:
        #         if i in s:
        #             a = s.replace(i, "")
        #             s = a
        #         else:
        #             continue
        #     b = s.strip().lower()
        #     r = b[::-1]
        #     if r == b:
        #         return True
        #     else:
        #         return False
        # else:
        #     b = s.strip().lower()
        #     r = b[::-1]
        #     if r == b:
        #         return True
        #     else:
        #         return False
        cleaned = ''.join(c.lower() for c in s if c.isalnum())
        cleaned = cleaned[::-1]
        left, right = 0, len(s)-1
        while left < right:
            while left<right and not s[left].isalnum():
                left+=1
            while left<right and not s[right].isalnum():
                right-=1
            if s[left].lower()!=s[right].lower():
                return False
            left += 1
            right -= 1
        return True

        