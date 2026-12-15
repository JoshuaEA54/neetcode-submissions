class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i = 0
        j = len(heights) - 1
        maximum_of_water = 0

        while i < j:
            
            maximum_of_water = max(
                maximum_of_water, min(heights[i], heights[j]) * (j - i)
            )

            if heights[i] >= heights[j]:
                j -= 1
            else:
                i += 1

        return maximum_of_water
            

            
