class Solution:
    def countValidStrings(self, n: int, k: int) -> int:
        ans=pow(26,k)*pow(25,n-k)
        return ans%(pow(10,9)+7)
        