# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def dfs(n_1, n_2):
            if n_1 is None and n_2 is None:
                return True
            
            if (n_1 is None and n_2 is not None) or (n_1 is not None and n_2 is None):
                return False
            
            if n_1.val != n_2.val:
                return False
            
            left = dfs(n_1.left, n_2.left)
            right = dfs(n_1.right, n_2.right)
            
            return left and right
        
        if root is None:
            return
        
        temp_result = dfs(root,subRoot)
        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)
        
        return left or right or temp_result
            
            