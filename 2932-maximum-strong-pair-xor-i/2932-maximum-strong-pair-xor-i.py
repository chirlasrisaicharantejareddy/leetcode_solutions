class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        L=[]
        for i in range(len(nums)):
            for j in range(i,len(nums)):
                if abs(nums[i]-nums[j])<=min(nums[i],nums[j]):
                    print(nums[i],nums[j])
                    L.append(nums[i]^nums[j])
        if len(L)!=0:
            return max(L)
        else:
            return 0
        