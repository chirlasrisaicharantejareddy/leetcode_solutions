class Solution:
    def minMoves(self, nums: List[int]) -> int:
        operations=0
        ele=max(nums)
        for i in range(len(nums)):
            operations=operations+(ele-nums[i])
        return operations
        