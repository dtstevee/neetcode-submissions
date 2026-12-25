# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def dfs(self, n_1, n_2):
        if n_1 is None and n_2 is None:
            return True
        
        if (
            (n_1 is None and n_2 is not None) 
            or (n_1 is not None and n_2 is None)
            or (n_1.val != n_2.val)
        ):
            return False
            
        return self.dfs(n_1.left, n_2.left) and self.dfs(n_1.right, n_2.right)
        
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None:
            return False
        
        return (
            self.dfs(root, subRoot)
            or self.isSubtree(root.left, subRoot)
            or self.isSubtree(root.right, subRoot)
        )
            