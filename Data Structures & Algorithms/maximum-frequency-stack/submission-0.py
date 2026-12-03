from collections import defaultdict

class FreqStack:

    def __init__(self):
        # Maps each value to its current frequency
        self.freq = defaultdict(int)
        # Maps each frequency count to a stack of values that reached that frequency
        self.group = defaultdict(list)
        # Tracks the current highest frequency in the stack
        self.max_freq = 0

    def push(self, val: int) -> None:
        f = self.freq[val] + 1
        self.freq[val] = f
        
        if f > self.max_freq:
            self.max_freq = f
            
        self.group[f].append(val)

    def pop(self) -> int:
        # Pop the most recently added element at the current max frequency
        val = self.group[self.max_freq].pop()
        self.freq[val] -= 1
        
        # If no elements remain at max_freq, decrement max_freq
        if not self.group[self.max_freq]:
            self.max_freq -= 1
            
        return val
