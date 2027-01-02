class Solution:
    def secondHighest(self, s: str) -> int:
        L=[]
        for i in range(len(s)):
            if not(s[i].isalpha()):
                if s[i] not in L:
                    L.append(s[i])
        if len(L)<=1:
            return -1
        else:
             L.remove(max(L))
             return int(max(L))
        