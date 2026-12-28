class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        SUM=0
        for i in range(len(chars)):
            SUM+=min(limits[i],word.count(chars[i]))
        return SUM
        