class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        if len(nums)==0:
            return []
        RES=[]
        a=nums[0]
        b=nums[0]
        for i in range(len(nums)-1):
            if nums[i]+1==nums[i+1]:
                b=nums[i+1]
            else:
                if a!=b:
                    RES.append(str(a)+"->"+str(b))
                    a=nums[i+1]
                    b=nums[i+1]
                else:
                    RES.append(str(b))
                    a=nums[i+1]
                    b=nums[i+1]
        if a!=b:
            RES.append(str(a)+"->"+str(b))
            a=nums[i+1]
            b=nums[i+1]
        else:
            RES.append(str(b))
        
        return RES
        