class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n=len(nums)
        pre=1
        post=1
        res=[1]* n
        for i in range (n):
            res[i]*=pre
            pre*=nums[i]
        for i in range(n-1,-1,-1):
            res[i]*=post
            post*=nums[i]
        return res
        '''
        res=[0]*len(nums)
        for i in range(len(nums)):
            prod=1
            for j in range(len(nums)):
                if i==j:
                    continue
                prod*=nums[j]
            res[i]=prod
        return res
        '''