class Solution:
    def longestBalanced(self, s: str) -> int:
        max_len = 0
        for i in range(len(s)):
            d = {}
            S=""
            for j in range(i, len(s)):
                S+=s[j]
                if s[j] not in d:
                    d[s[j]] = 1
                else:
                    d[s[j]] += 1
                
                L = list(d.values())
                a = True
                for k in range(len(L) - 1):
                    if L[k] != L[k + 1]:
                        a = False
                        break
                if a:
                    max_len = max(max_len,len(S))
        return max_len