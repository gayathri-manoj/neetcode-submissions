class Solution:
    def find132pattern(self, nums: List[int]) -> bool:
        '''
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if nums[i] < nums[k] < nums[j]:
                        return True
        return False
        '''
        stack =[]
        second =float ('-inf')
        for i in range(len(nums)-1,-1,-1):
            if nums[i]<second:
                return True 
            while stack and nums[i]>stack[-1]:
                second=stack.pop()
            stack.append(nums[i])
        return False