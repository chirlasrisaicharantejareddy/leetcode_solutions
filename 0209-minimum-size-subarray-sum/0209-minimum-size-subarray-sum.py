class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        window_sum=0
        min_len=float('inf')
        left=0
        for right in range(len(nums)):
            window_sum+=nums[right]
            while window_sum>=target:
                min_len=min(min_len,right-left+1)
                window_sum=window_sum-nums[left]
                left=left+1
        if min_len==float('inf'):
            return 0
        return min_len