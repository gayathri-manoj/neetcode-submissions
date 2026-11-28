class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        tmp = []
        for i in nums:
            if i!=0:
                tmp.append(i)
        for j in range(len(nums)):
            if j<len(tmp):
                nums[j]=tmp[j]
            else:
               nums[j]=0 