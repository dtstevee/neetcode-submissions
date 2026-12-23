class Solution:
    def climbStairs(self, n: int) -> int:
        state = [1,2]
        index = 2
        
        if n <= 2:
            return state[n - 1]

        while len(state) < n:
            new_s = state[index - 1] + state[index - 2]
            state.append(new_s)
            index += 1
            
        return state[-1]
            