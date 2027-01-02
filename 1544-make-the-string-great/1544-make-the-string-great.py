class Solution:
    def makeGood(self, s: str) -> str:
        if len(s)==1:
            return s
        stack=[]
        for i in range(len(s)):
            if len(stack)==0:
                stack.append(s[i])
            else:
               
                if s[i].isupper():
                    if s[i].lower()==stack[len(stack)-1]:
                        stack.pop()
                    else:
                        stack.append(s[i])
                elif s[i].islower():
                    if s[i].upper()==stack[len(stack)-1]:
                        stack.pop()
                    else:
                        stack.append(s[i])
        res="".join(stack)
        return res

        
            

        