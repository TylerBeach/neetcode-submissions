# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def dfs(node):
            if not node:
                # return Balanced, Depth
                return [True, 0]

            # get left and right values ^ should be True 0 at bottom
            left, right = dfs(node.left), dfs(node.right)

            # check if left and right returned not node
            # then check if the diff between the left and right exceeds 1
            balanced = left[0] and right[0] and abs(left[1] - right[1]) <= 1

            # then we can return the balanced status and the longest subtree l/r
            return [balanced, 1 + max(left[1], right[1])]
        return dfs(root)[0]

