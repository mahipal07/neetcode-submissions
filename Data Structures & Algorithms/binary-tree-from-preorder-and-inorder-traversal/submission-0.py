# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Map each value to its index in inorder for O(1) lookups
        inorder_map = {val: idx for idx, val in enumerate(inorder)}
        self.pre_idx = 0

        def dfs(left: int, right: int) -> Optional[TreeNode]:
            # Base case: no elements to construct the subtree
            if left > right:
                return None

            # Pick the current root from preorder and advance the pointer
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)

            # Split inorder into left and right subtrees using the root's index
            mid = inorder_map[root_val]
            root.left = dfs(left, mid - 1)
            root.right = dfs(mid + 1, right)

            return root

        return dfs(0, len(inorder) - 1)
