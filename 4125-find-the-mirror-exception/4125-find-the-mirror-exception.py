class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        s=set(nums)
        s=list(s)
        print(s)
        for i in range(len(s)):
            temp=s[i]
            rev=0
            while temp>0:
                rem=temp%10
                rev=rev*10+rem
                temp=temp//10
            if rev not in nums:
                return s[i]
        return -1
        