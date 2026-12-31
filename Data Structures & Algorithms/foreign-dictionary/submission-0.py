class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # 1. Initialize adjacency list with all unique characters
        adj = {c: set() for w in words for c in w}

        # 2. Build edges from adjacent word pairs
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            min_len = min(len(w1), len(w2))

            # Invalid case: longer word is a prefix match before shorter word
            if len(w1) > len(w2) and w1[:min_len] == w2[:min_len]:
                return ""

            for j in range(min_len):
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        # 3. Post-order DFS topological sort with cycle detection
        visited = {}  # False = visited & processed, True = in current path
        res = []

        def dfs(char: str) -> bool:
            if char in visited:
                return visited[char]

            visited[char] = True
            for nei in adj[char]:
                if dfs(nei):
                    return True
            visited[char] = False
            res.append(char)
            return False

        for char in adj:
            if dfs(char):
                return ""

        res.reverse()
        return "".join(res)
