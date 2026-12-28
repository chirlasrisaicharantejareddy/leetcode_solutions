class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        SUM=0
        for i in range(len(nums)):
            L=[]
            for j in range(i,len(nums)):
                L.append(nums[j])
                res=max(L)/min(L)
                SUM+=res
        return SUM


        