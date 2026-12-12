class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None  # Stores the complete word at the end node

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # 1. Build the Trie from the list of words
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word

        rows, cols = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            char = board[r][c]
            curr_node = parent.children[char]

            # Check if we reached the end of a valid word
            if curr_node.word:
                res.append(curr_node.word)
                curr_node.word = None  # Prevent duplicate entries

            # Mark cell as visited for the current path
            board[r][c] = "#"

            # Explore 4 neighboring directions
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in curr_node.children:
                    dfs(nr, nc, curr_node)

            # Backtrack: restore the original character
            board[r][c] = char

            # Optimization: prune leaf nodes to avoid redundant checks
            if not curr_node.children:
                parent.children.pop(char)

        # 2. Start DFS from every cell that matches a root child
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return res
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None  # Stores the complete word at the end node

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # 1. Build the Trie from the list of words
        root = TrieNode()
        for word in words:
            node = root
            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()
                node = node.children[char]
            node.word = word

        rows, cols = len(board), len(board[0])
        res = []

        def dfs(r, c, parent):
            char = board[r][c]
            curr_node = parent.children[char]

            # Check if we reached the end of a valid word
            if curr_node.word:
                res.append(curr_node.word)
                curr_node.word = None  # Prevent duplicate entries

            # Mark cell as visited for the current path
            board[r][c] = "#"

            # Explore 4 neighboring directions
            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in curr_node.children:
                    dfs(nr, nc, curr_node)

            # Backtrack: restore the original character
            board[r][c] = char

            # Optimization: prune leaf nodes to avoid redundant checks
            if not curr_node.children:
                parent.children.pop(char)

        # 2. Start DFS from every cell that matches a root child
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)

        return res
 
        