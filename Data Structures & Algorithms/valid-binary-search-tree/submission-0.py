# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node, left, right):
            # An empty node is valid by definition
            if not node:
                return True
            
            # The current node's value must be strictly between left and right bounds
            if not (left < node.val < right):
                return False
            
            # Left subtree: upper bound becomes current node's value
            # Right subtree: lower bound becomes current node's value
            return (valid(node.left, left, node.val) and 
                    valid(node.right, node.val, right))
        
        return valid(root, float("-inf"), float("inf"))
