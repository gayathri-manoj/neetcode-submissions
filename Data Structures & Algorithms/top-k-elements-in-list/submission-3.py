from collections import Counter  #this is the import statement for the code using Counter 
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        count={}
        for i in nums:
            count[i]=1+count.get(i,0)
        arr=[]
        for i,j in count.items():
            arr.append([j,i])
        res=[]
        arr.sort()
        while len(res)<k:
            res.append(arr.pop()[1])
        return res
        '''
        res=[]
        for i,c in Counter(nums).most_common(k):   #most common is a func in py
            res.append(i)
        return res