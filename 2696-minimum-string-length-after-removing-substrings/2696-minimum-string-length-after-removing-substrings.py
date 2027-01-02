class Solution:
    def minLength(self, s: str) -> int:
        stack=[]
        for i in range(len(s)):
            if len(stack)==0:
                stack.append(s[i])
            else:
                if s[i]=="B":
                    if stack[len(stack)-1]=="A":
                        stack.pop()
                    else:
                        stack.append(s[i])
                elif s[i]=="D":
                    if stack[len(stack)-1]=="C":
                        stack.pop()
                    else:
                        stack.append(s[i])
                else:
                    stack.append(s[i])
        res=len(stack)
        return res
        