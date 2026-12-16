class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res=[[]]
        for x in nums:
            new=[]
            for s in res:
                total=sum(s)
                while total+x<=target:
                    s=s+[x]
                    total +=x
                    new.append(s)
            res+=new
        ans=[]
        for s in res:
            if sum(s)==target:
               ans.append(s)
        return ans 