class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []

        digit_to_char = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }
        res = []

        def backtrack(i: int, cur_str: str):
            if len(cur_str) == len(digits):
                res.append(cur_str)
                return

            for char in digit_to_char[digits[i]]:
                backtrack(i + 1, cur_str + char)

        backtrack(0, "")
        return res
