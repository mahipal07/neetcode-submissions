class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        pass_change = [0] * 1001
        
        for num_passengers, start, end in trips:
            pass_change[start] += num_passengers
            pass_change[end] -= num_passengers
            
        cur_passengers = 0
        for change in pass_change:
            cur_passengers += change
            if cur_passengers > capacity:
                return False
                
        return True
