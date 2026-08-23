# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        def check(node):
            if not node:
                return 0  # Height of an empty subtree
            
            left = check(node.left)
            if left == -1:
                return -1  # Left subtree is not balanced
            
            right = check(node.right)
            if right == -1:
                return -1  # Right subtree is not balanced
            
            if abs(left - right) > 1:
                return -1  # Current node is not balanced
            
            return max(left, right) + 1  # Return height
        
        return check(root) != -1



        
    
        