class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        L=[]
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if abs(nums[i]-nums[j])==k:
                    L.append(nums[i]+nums[j])
                   
        return len(set(L))
        