class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        L=[]
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                L.append(matrix[i][j])
        L.sort()
        ans=L[k-1]
        return ans
        