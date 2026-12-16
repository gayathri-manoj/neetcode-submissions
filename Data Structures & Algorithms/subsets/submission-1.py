class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res=[]
        subset=[]
        def backtracking(i:int):
            if i == len(nums):
                res.append(list(subset))
                return 
            subset.append(nums[i])
            backtracking(i+1)
            subset.pop()
            backtracking(i+1)
        backtracking(0)
        return res 
        '''
        res=[[]]
        for i in nums:
            for j in res[:]:
                res.append(j+[i])
        return res
        '''