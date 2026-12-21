# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int: 
        total = 0
        def findpathsum(root,target,current_sum,prefixsum):
            nonlocal total 
            if root is None:
                return 0
            current_sum += root.val
            if prefixsum[current_sum - target]!=0:
                total += prefixsum[current_sum - target]
            prefixsum[current_sum] += 1
            findpathsum(root.left,target,current_sum,prefixsum)
            findpathsum(root.right,target,current_sum,prefixsum)
            prefixsum[current_sum] -= 1
            current_sum -= root.val
            return total
        
        pathsum = defaultdict(int)
        pathsum[0] = 1 
        return findpathsum(root,targetSum,0,pathsum)


            
        