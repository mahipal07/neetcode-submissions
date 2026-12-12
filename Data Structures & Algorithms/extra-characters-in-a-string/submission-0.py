class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        n = len(s)
        word_set = set(dictionary)
        
        # dp[i] represents the minimum extra characters in the suffix s[i:]
        dp = [0] * (n + 1)
        
        for i in range(n - 1, -1, -1):
            # Case 1: Treat s[i] as an extra character
            dp[i] = 1 + dp[i + 1]
            
            # Case 2: Try matching any dictionary word starting at index i
            for j in range(i, n):
                if s[i : j + 1] in word_set:
                    dp[i] = min(dp[i], dp[j + 1])
                    
        return dp[0]
class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        n = len(s)
        word_set = set(dictionary)
        
        # dp[i] represents the minimum extra characters in the suffix s[i:]
        dp = [0] * (n + 1)
        
        for i in range(n - 1, -1, -1):
            # Case 1: Treat s[i] as an extra character
            dp[i] = 1 + dp[i + 1]
            
            # Case 2: Try matching any dictionary word starting at index i
            for j in range(i, n):
                if s[i : j + 1] in word_set:
                    dp[i] = min(dp[i], dp[j + 1])
                    
        return dp[0]
 
        