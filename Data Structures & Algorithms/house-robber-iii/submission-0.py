class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        # Returns a tuple: (rob_current, skip_current)
        def dfs(node: Optional[TreeNode]) -> tuple[int, int]:
            if not node:
                return (0, 0)
            
            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)
            
            # Option 1: Rob current node -> cannot rob immediate children
            rob_current = node.val + left_skip + right_skip
            
            # Option 2: Skip current node -> take max possible from each child
            skip_current = max(left_rob, left_skip) + max(right_rob, right_skip)
            
            return (rob_current, skip_current)
        
        return max(dfs(root))
