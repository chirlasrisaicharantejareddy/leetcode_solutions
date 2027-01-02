class Solution:
    def buildArray(self, target: list[int], n: int) -> list[str]:
        L=[]
        for i in range(1,n+1):
            L.append(i)
        res=[]
        stack=[]
        for i in range(len(L)):
            if L[i] in target:
                stack.append(L[i])
                res.append("Push")
                if stack==target:
                    return res
            else:
                res.append("Push")
                res.append("Pop")
        return res


        