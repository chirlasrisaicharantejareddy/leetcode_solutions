class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        if s1==s2:
            return []
        res=[]
        i=0
        j=0
        r1=""
        r2=""
        while i<len(s1) and j<len(s2):
            if s1[i]!=s2[j]:
                r1+=s1[i]
                r2+=s2[j]
                i=i+1
                j=j+1
            else:
                if r1!=r2:
                    res.append([r1,r2])
                    r1=""
                    r2=""
                else:
                    i=i+1
                    j=j+1
        if r1!="" and r2!="":
            res.append([r1,r2])

        return res



        