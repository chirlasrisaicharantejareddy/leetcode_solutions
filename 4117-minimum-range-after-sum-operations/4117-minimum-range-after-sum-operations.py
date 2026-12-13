class Solution:
    def minRange(self, a: int, b: int, c: int) -> int:
        L=[]
        L.append(a)
        L.append(b)
        L.append(c)
        L.sort()
        if L[0]+L[1]<L[2]:
            L[2]=L[0]+L[1]
        return max(L)-min(L)
        