class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        even=[]
        odd=[]
        for i in range(len(nums)):
            if nums[i]%2==0:
                even.append(nums[i])
            else:
                odd.append(nums[i])
        res=[]
        e=0
        o=0
        for i in range(len(nums)):
            if i%2==0:
                res.append(even[e])
                e+=1
            else:
                res.append(odd[o])
                o+=1
        return res


        

        
           
        
        