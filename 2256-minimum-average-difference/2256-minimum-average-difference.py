class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        L=[]
        OVERALL_SUM=sum(nums)
        SUM=0
        for i in range(len(nums)):
            SUM+=nums[i]
            avg1=SUM//(i+1)
            if len(nums)-1!=i:
                avg2=(OVERALL_SUM-SUM)//(len(nums)-(i+1))
            else:
                avg2=0
            L.append(abs(avg1-avg2))
        ans=L.index(min(L))
        return ans



        