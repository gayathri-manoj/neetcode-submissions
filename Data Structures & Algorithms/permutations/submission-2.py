from itertools import permutations
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res=[]
        for i in permutations(nums):
            res.append(list(i))
        return res
        '''
        l = []
        def f(a) :
            if len(a) == len(nums):
                l.append(a.copy())
                return
            for i in nums:
                if i not in a:
                    a.append(i)
                    f(a)
                    a.pop()
        f([])
        return l
        '''