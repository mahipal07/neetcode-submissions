class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        max_area = 0
        stack = []  # Pair: (start_index, height)

        for i, h in enumerate(heights):
            start = i
            # Pop bars taller than the current height
            while stack and stack[-1][1] > h:
                index, height = stack.pop()
                max_area = max(max_area, height * (i - index))
                # The current shorter bar can extend backward to the popped bar's index
                start = index
            stack.append((start, h))

        # Process remaining bars in the stack that extend to the end of the histogram
        for i, h in stack:
            max_area = max(max_area, h * (len(heights) - i))

        return max_area
