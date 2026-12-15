class Solution:
    def isValid(self, s: str) -> bool:
        '''
        while '()' in s or '{}' in s or '[]' in s:
            s= s.replace('()','')
            s=s.replace('{}','')
            s=s.replace('[]','')
        return s == ''
        '''
        stack=[]
        ch={")":"(","]":"[","}":"{"}
        for i in s :
            if i in ch:
                if stack and stack[-1]==ch[i]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(i)
        if not stack:
            return True 
        else: 
            return False 