class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        greater_temps = [0] * len(temperatures)
        stack = [] # (temp,idx)

        for i, temp in enumerate(temperatures):
            
            while stack and stack[-1][0] < temp:
                min_index = stack.pop()[1]
                greater_temps[min_index] = i - min_index

            stack.append((temp, i))
        
        return greater_temps
            
