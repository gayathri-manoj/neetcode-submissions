class Solution:
    def beautifulSubsets(self, nums: List[int], k: int) -> int:
        subsets=[[]]
        for x in sorted(nums):
            new=[]
            for s in subsets:
                if x-k not in s:
                    new.append(s+[x])
            subsets+=new
        return len(subsets)-1
