class Solution:
    def countFairPairs(self, nums: List[int], lower: int, upper: int) -> int:
        nums.sort()
        if len(nums)==1:
            return 0
        def count_pairs(target):
            left=0
            count=0
            right=len(nums)-1
            while left<right:
                if nums[left]+nums[right]<=target:
                    count+=(right-left)
                    left+=1
                else:
                    right=right-1
            return count
        return count_pairs(upper)-count_pairs(lower-1)
        