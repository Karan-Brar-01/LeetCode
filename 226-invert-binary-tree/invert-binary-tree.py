# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        def dfs(root):
            if root is None:
                return root
            lc = dfs(root.left)
            rc = dfs(root.right)
            root.left = rc
            root.right = lc
            return root 
        dfs(root)
        return root

            