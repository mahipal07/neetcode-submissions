# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None

        # 1. Search for the node to remove
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            # 2. Node found: handle the 3 deletion cases
            # Case 1 & 2: Node has 0 or 1 child
            if not root.left:
                return root.right
            if not root.right:
                return root.left

            # Case 3: Node has 2 children
            # Find the in-order successor (smallest value in the right subtree)
            curr = root.right
            while curr.left:
                curr = curr.left
            
            # Copy the successor's value to the current node and delete the successor
            root.val = curr.val
            root.right = self.deleteNode(root.right, curr.val)

        return root

        