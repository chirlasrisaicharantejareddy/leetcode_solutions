class Solution:
    def sortVowels(self, s: str) -> str:
        d={}
        for i in range(len(s)):
            if s[i] in "aeiou":
                if s[i] not in d and s[i]:
                    d[s[i]]=1
                else:
                    d[s[i]]+=1
        sorted_d = dict(sorted(d.items(), key=lambda item: item[1], reverse=True))
        L=[]
        for key,value in sorted_d.items():
            for j in range(value):
                L.append(key)
        k=0
        print(L)
        res=""
        for i in range(len(s)):
            if s[i] not in "aeiou":
                res+=s[i]
            else:
                res+=L[k]
                k+=1
        return res
                