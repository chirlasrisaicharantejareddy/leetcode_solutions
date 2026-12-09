class Solution:
    def percentageLetter(self, s: str, letter: str) -> int:
        COUNT=s.count(letter)
        print(COUNT)
        res=floor((COUNT/len(s))*100)
        return res
        