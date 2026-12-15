class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''bruteforce
        res=[]
        for i in range(len(temperatures)):
            for j in range(i+1,len(temperatures)):
                if temperatures[j]>temperatures[i]:
                    indx=j-i
                    res.append(indx)
                    break
            else:
                res.append(0)
        return res
        '''
        #stack method 
        res=[0]*len(temperatures) 
        stack=[]
        for i,t in enumerate(temperatures):
            while stack and t>stack[-1][0]:
                stackt,stackidx=stack.pop()
                res[stackidx]=i-stackidx
            stack.append((t,i)) #to be given as tuple
        return res
