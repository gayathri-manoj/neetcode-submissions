class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l=0
        sum1=0
        res=float("inf")
        for r in range(len(nums)):
            sum1+=nums[r]
            while sum1>=target:
                res=min(r-l+1,res)
                sum1-=nums[l]
                l+=1
        if res==float("inf"):
            return 0 
        else:
            return res 
