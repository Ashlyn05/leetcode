class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        d={")":"(","}":"{","]":"["}
        for i in s:
            if i in "({[":
                stack.append(i)
            else:
                if not stack or stack[-1]!=d[i]:
                    return False
                else :
                    stack.pop()
        return len(stack)==0
            
