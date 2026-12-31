class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u,v=edges[0]
        if u in edges[1]:
            return u
        else:
            return v
        