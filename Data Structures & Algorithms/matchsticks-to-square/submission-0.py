class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        total_length = sum(matchsticks)
        
        # A square requires 4 equal sides, so total length must be divisible by 4
        if total_length % 4 != 0:
            return False
        
        side_length = total_length // 4
        
        # Sorting in descending order fails early if a stick is too long
        matchsticks.sort(reverse=True)
        
        if matchsticks[0] > side_length:
            return False
        
        sides = [0] * 4
        
        def backtrack(index: int) -> bool:
            if index == len(matchsticks):
                return True
            
            for i in range(4):
                # Check if the current matchstick fits in side i
                if sides[i] + matchsticks[index] <= side_length:
                    sides[i] += matchsticks[index]
                    if backtrack(index + 1):
                        return True
                    sides[i] -= matchsticks[index]
                
                # Pruning: If this side is currently empty (0), placing the stick here 
                # failed, so trying it in subsequent empty sides will also fail
                if sides[i] == 0:
                    break
                    
            return False
        
        return backtrack(0)
