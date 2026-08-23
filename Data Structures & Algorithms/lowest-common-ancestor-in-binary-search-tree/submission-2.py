# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
         while root:
            if p.val < root.val and q.val < root.val:
                root = root.left  # Both in left subtree
            elif p.val > root.val and q.val > root.val:
                root = root.right  # Both in right subtree
            else:
                return root  # p and q are on opposite sides (or one is root

        