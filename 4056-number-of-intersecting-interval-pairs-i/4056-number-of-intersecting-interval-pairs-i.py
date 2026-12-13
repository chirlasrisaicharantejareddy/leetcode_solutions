class Solution:
    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
        count=0
        for i in range(len(intervals)):
            for j in range(i+1,len(intervals)):
                p,q=intervals[i]
                r,s=intervals[j]
                if p<=min(r,s)<=q or r<=min(p,q)<=s:
                    count+=1

        return count

