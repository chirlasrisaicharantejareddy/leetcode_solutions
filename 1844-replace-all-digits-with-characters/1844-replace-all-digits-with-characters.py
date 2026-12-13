class Solution:
    def replaceDigits(self, s: str) -> str:
        res=""
        for i in range(len(s)):
            if s[i].isdigit():
                value=(ord(s[i-1]))
                store=value+int(s[i])
                res+=chr(store)
                
            else:
                res+=s[i]
        return res
        