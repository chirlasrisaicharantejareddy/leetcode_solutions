class Solution:
    def sumDivisibleByK(self, nums: List[int], k: int) -> int:
        d={}
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]]=1
            else:
                d[nums[i]]+=1
        SUM=0
        for key,value in d.items():
            if value%k==0:
                SUM+=(key*value)
        return SUM
        