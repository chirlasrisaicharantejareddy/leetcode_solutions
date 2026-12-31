class Solution:
    def reversePrefix(self, s: str, k: int) -> str:
        res1=""
        res2=""
        for i in range(len(s)):
            if i<k:
                res1+=s[i]
            else:
                res2+=s[i]
        final=res1[::-1]+res2
        return final
        