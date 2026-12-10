class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        '''
        tmp = []
        for i in nums:
            if i!=0:
                tmp.append(i)
        for j in range(len(nums)):
            if j<len(tmp):
                nums[j]=tmp[j]
            else:
                nums[j]=0
        
        l=0
        for r in range(len(nums)):
            if nums[r]!=0:
                nums[l]=nums[r]
                l+=1
        while l<len(nums):
            nums[l]=0
            l+=1
        '''
        l=0
        for r in range(len(nums)):
            if nums[r]:
                temp = nums[l]
                nums[l] = nums[r]
                nums[r] = temp
                l+=1