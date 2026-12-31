class Solution:
    def findValidElements(self, nums: list[int]) -> list[int]:
        res=[]
        for i in range(len(nums)):
            if i==0 or i==len(nums)-1:
                res.append(nums[i])
            else:
                L1=nums[:i]
                L2=nums[i+1:]
                a=True
                b=True
                for j in range(len(L1)):
                    if L1[j]>=nums[i]:
                        a=False
                for j in range(len(L2)):
                    if L2[j]>=nums[i]:
                        b=False
                if a==True or b==True:
                    res.append(nums[i])
        return res

        
        