# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node: TreeNode, max_val: int) -> int:
            if not node:
                return 0
            
            # A node is good if its value is >= the max value on the path so far
            res = 1 if node.val >= max_val else 0
            
            # Update the max value for the children's paths
            max_val = max(max_val, node.val)
            
            # Count good nodes in left and right subtrees
            res += dfs(node.left, max_val)
            res += dfs(node.right, max_val)
            
            return res
            
        return dfs(root, root.val)
