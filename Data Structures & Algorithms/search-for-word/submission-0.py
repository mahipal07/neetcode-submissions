class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        path = set()

        def dfs(r, c, i):
            # Base case: all characters in the word have been matched
            if i == len(word):
                return True
            
            # Out of bounds, character mismatch, or cell already used in current path
            if (r < 0 or c < 0 or 
                r >= ROWS or c >= COLS or 
                word[i] != board[r][c] or 
                (r, c) in path):
                return False

            # Mark current cell as visited
            path.add((r, c))
            
            # Explore all 4 adjacent directions (down, up, right, left)
            res = (dfs(r + 1, c, i + 1) or
                   dfs(r - 1, c, i + 1) or
                   dfs(r, c + 1, i + 1) or
                   dfs(r, c - 1, i + 1))
            
            # Backtrack: unmark current cell so other paths can use it
            path.remove((r, c))
            return res

        # Try starting the word from every cell in the grid
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
                    
        return False
