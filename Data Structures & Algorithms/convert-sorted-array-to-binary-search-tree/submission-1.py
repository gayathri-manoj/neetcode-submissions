class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def tree(l,r):
            if l>r:
                return None
            m=(l+r)//2
            node=TreeNode(nums[m])
            node.left=tree(l,m-1)
            node.right=tree(m+1,r)
            return node 
        return tree(0,len(nums)-1)