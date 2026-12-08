class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        best = 0
        while left < right:
            width = right - left
            area = width*min(heights[right],heights[left])
            if heights[right] < heights[left]:
                right -= 1
            else: 
                left += 1
            best = max(best, area)
        return best
            
                


        