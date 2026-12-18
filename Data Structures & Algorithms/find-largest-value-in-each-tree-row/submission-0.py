# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections

class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        res=[]
        q=collections.deque()
        q.append(root)
        while q:
            maxr=q[0].val
            for i in range(len(q)):
                node=q.popleft()
                maxr=max(maxr,node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            res.append(maxr)
        return res