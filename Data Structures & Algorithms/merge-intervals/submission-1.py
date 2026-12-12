class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        #sortinterval=sorted(key = lambda x : x[^^0^^])
        intervals.sort()
        res=[]
        for i,j in intervals:
            if not res or i>res[-1][1]:
                res.append([i,j])
            else:
                res[-1][1]=max(j,res[-1][1])
        return res

