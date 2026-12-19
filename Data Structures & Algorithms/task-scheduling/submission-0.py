from collections import Counter
from typing import List

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        max_freq = max(counts.values())
        
        # Count how many tasks share the maximum frequency
        max_count = sum(1 for c in counts.values() if c == max_freq)
        
        # Formula for the minimum frame size dictated by the most frequent task(s)
        min_cycles = (max_freq - 1) * (n + 1) + max_count
        
        # If there are enough other tasks to fill all idle slots, 
        # we just need len(tasks) cycles with zero idle time
        return max(len(tasks), min_cycles)
