class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        arr=[]
        count=0
        for i in nums:
            if i!=0:
                arr.append(i)
            else:
                count+=1
        nums[:] = arr+[0]*count  
        return nums            