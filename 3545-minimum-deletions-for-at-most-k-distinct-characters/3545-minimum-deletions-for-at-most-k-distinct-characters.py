class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in range(len(s)):
            if s[i] not in d:
                d[s[i]]=1
            else:
                d[s[i]]+=1
        count=0
        SUM=0
        print(d)
        for value in sorted(d.values(), reverse=True):
            count+=1
            if count>k:
                SUM+=value
        return SUM


        