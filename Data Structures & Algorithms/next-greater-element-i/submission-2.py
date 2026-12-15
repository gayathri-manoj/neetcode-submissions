class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        '''
        n = len(nums2)
        stack = []
        for i in nums1:
            a = -1
            for j in range(n - 1, -1, -1):
                if nums2[j] > i:
                    a = nums2[j]
                elif nums2[j] == i:
                    break
            stack.append(a)
        return stack
        '''
        numsindex={}
        i=0
        for num in nums1:
            numsindex[num]=i
            i+=1
        res=[-1]*len(nums1)
        for i in range(len(nums2)):
            if nums2[i] not in numsindex:
                continue 
            for j in range(i+1,len(nums2)):
                if nums2[j]>nums2[i]:
                    a=numsindex[nums2[i]]
                    res[a]=nums2[j]
                    break
        return res


