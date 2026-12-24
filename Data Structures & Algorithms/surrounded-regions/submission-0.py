class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int) -> None:
            if (
                r < 0
                or c < 0
                or r >= rows
                or c >= cols
                or board[r][c] != "O"
            ):
                return
            board[r][c] = "#"  # Temporarily mark as unsurrounded
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

        # 1. Capture unsurrounded regions (border 'O's and connected 'O's)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O" and (
                    r in (0, rows - 1) or c in (0, cols - 1)
                ):
                    dfs(r, c)

        # 2. Flip remaining 'O's to 'X' and restore '#' back to 'O'
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "#":
                    board[r][c] = "O"
