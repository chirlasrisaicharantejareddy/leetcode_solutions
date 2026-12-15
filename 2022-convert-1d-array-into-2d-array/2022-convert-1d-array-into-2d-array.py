import numpy as np
class Solution:
    def construct2DArray(self, original: List[int], m: int, n: int) -> List[List[int]]:
        if len(original)!=m*n:
            return []
        index=0
        final=[]
        for i in range(m):
            res=[]
            for j in range(n):
                res.append(original[index])
                index+=1
            final.append(res)
        return final
        