class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxsubarr=nums[0]
        currsum =0
        for i in nums:
            if currsum<0:
                currsum=0
            currsum+=i
            maxsubarr=max(maxsubarr,currsum)
        return maxsubarr