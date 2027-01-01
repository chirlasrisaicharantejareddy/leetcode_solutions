class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:

        count=0
        temp=num
        num=str(num)
        for i in range((len(num)-k)+1):
            div=num[i:i+k]
            div=int(div)
            if div!=0:
                if temp%div==0:
                    count+=1
        return count
        