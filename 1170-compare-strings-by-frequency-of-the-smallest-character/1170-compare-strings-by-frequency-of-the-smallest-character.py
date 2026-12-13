class Solution:
    def numSmallerByFrequency(self, queries: list[str], words: list[str]) -> list[int]:
        L=[]
        for i in range(len(queries)):
            res1=sorted(queries[i])
            count=0
            for j in range(len(words)):
                res2=sorted(words[j])
                if queries[i].count(res1[0])<words[j].count(res2[0]):
                    count+=1
            L.append(count)
        return L

            



        