class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        
        def backtrack(open_count: int, close_count: int, current: str):
            # Base case: valid combination reached
            if len(current) == 2 * n:
                res.append(current)
                return
            
            # Add an opening parenthesis if we haven't used all n
            if open_count < n:
                backtrack(open_count + 1, close_count, current + "(")
                
            # Add a closing parenthesis only if it matches an unclosed opening one
            if close_count < open_count:
                backtrack(open_count, close_count + 1, current + ")")
                
        backtrack(0, 0, "")
        return res
