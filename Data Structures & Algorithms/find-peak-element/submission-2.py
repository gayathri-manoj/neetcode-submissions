class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        '''
        for i in range(len(nums)-1):
            if nums[i]>nums[i+1]:
                return i
        return len(nums)-1
        '''
        l=0
        r=len(nums)-1
        while l<r:
            mid=(l+r)//2
            if nums[mid]<nums[mid+1]:
                l=mid+1
            else :
                r=mid
        return l





