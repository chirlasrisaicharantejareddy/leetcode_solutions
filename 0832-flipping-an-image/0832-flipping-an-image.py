class Solution:
    def flipAndInvertImage(self, image: list[list[int]]) -> list[list[int]]:
        res=[]
        for img in image:
            L=img
            L.reverse()
            res.append(L)
        for i in range(len(res)):
            for j in range(len(res[0])):
                if res[i][j]==0:
                    res[i][j]=1
                else:
                    res[i][j]=0
        return res
        