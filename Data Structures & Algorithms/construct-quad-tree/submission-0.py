class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        def dfs(n: int, r: int, c: int) -> 'Node':
            all_same = True
            for i in range(n):
                for j in range(n):
                    if grid[r][c] != grid[r + i][c + j]:
                        all_same = False
                        break
                if not all_same:
                    break
            
            if all_same:
                return Node(val=bool(grid[r][c]), isLeaf=True)
            
            half = n // 2
            topLeft = dfs(half, r, c)
            topRight = dfs(half, r, c + half)
            bottomLeft = dfs(half, r + half, c)
            bottomRight = dfs(half, r + half, c + half)
            
            return Node(
                val=True, 
                isLeaf=False, 
                topLeft=topLeft, 
                topRight=topRight, 
                bottomLeft=bottomLeft, 
                bottomRight=bottomRight
            )
            
        return dfs(len(grid), 0, 0)
