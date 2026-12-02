class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        curr_num = 0
        curr_str = ""

        for char in s:
            if char.isdigit():
                # Build multi-digit numbers (e.g., '100')
                curr_num = curr_num * 10 + int(char)
            elif char == "[":
                # Push the current state onto the stack and reset
                stack.append((curr_str, curr_num))
                curr_str = ""
                curr_num = 0
            elif char == "]":
                # Pop the last state and append the repeated current string
                prev_str, num = stack.pop()
                curr_str = prev_str + (curr_str * num)
            else:
                # Append regular lowercase letters
                curr_str += char

        return curr_str
