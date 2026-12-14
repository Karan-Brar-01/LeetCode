# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        def diameter(root,max_dia):
            if root is None:
                return 0
            lh = diameter(root.left,max_dia)
            rh = diameter(root.right,max_dia)
            curr_dia = lh+rh
            max_dia[0] = max(max_dia[0],curr_dia)
            return 1+max(rh,lh)
        max_dia = [0]
        
        diameter(root,max_dia)
        return max_dia[0]

        