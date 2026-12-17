class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        word_set = set(wordDict)
        memo = {}

        def dfs(i: int) -> List[str]:
            if i == len(s):
                return [""]
            if i in memo:
                return memo[i]

            res = []
            for j in range(i + 1, len(s) + 1):
                word = s[i:j]
                if word in word_set:
                    for sub in dfs(j):
                        if sub:
                            res.append(word + " " + sub)
                        else:
                            res.append(word)

            memo[i] = res
            return res

        return dfs(0)
