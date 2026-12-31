class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        SUM=0
        for i in range(len(nums)):
            if i%2==0:
                SUM+=nums[i]
            else:
                SUM-=nums[i]
        return SUM
        