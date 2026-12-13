class Solution:
    def numOfUnplacedFruits(self, fruits: List[int], baskets: List[int]) -> int:
        L=[0]*len(baskets)
        count=0
        for i in range(len(fruits)):
            flag=0
            for j in range(len(fruits)):
                if fruits[i]<=baskets[j]:
                    if L[j]==0:
                        L[j]=1
                        flag=1
                        break
            if flag==0:
                count+=1
        return  count

        