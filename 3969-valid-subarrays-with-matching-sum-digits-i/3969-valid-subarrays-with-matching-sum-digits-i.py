class Solution:
    def countValidSubarrays(self, nums: list[int], x: int) -> int:
        count=0
        for i in range(len(nums)):
            SUM=0
            for j in range(i,len(nums)):
                SUM+=nums[j]
                if SUM%10==x:
                    temp=SUM
                    while temp>=10:
                        temp=temp//10
                    if temp==x:
                        count+=1
        return count

        return count


        