# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        

        # recursively iterate and return 1 + next call for depth and take max of that 
        if not root:
            return 0
 
        return  1 + max(self.maxDepth(root.left), self.maxDepth(root.right))