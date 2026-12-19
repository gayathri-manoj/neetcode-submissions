class Solution:
    def calculate(self, s: str) -> int:
        stk =[]
        sign='+'
        num=0
        for i in range (len(s)):
            if s[i].isdigit():
                num = num*10 + int(s[i])
            if s[i] in '+-*/' or i==len(s)-1:
                if sign == '+':
                    stk.append(num)
                elif sign == '-':
                    stk.append(-num)
                elif sign == '*':
                    stk.append(stk.pop()*num)
                elif sign == '/':
                    stk.append(int(stk.pop()/num))
                sign = s[i]
                num =0
        return sum(stk)