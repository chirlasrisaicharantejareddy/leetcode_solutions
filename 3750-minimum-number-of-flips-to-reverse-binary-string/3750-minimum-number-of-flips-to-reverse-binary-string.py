class Solution:
    def minimumFlips(self, n: int) -> int:
        RES1=bin(n)[2:]
        RES2=RES1[::-1]
        count=0
        for i in range(len(RES1)):
            if RES1[i]!=RES2[i]:
                count+=1
        return count

        