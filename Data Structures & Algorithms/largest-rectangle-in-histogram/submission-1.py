class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        left_max = [-1] * n
        right_max = [-1] * n
        maxHeight = 0
        for i in range(n):
            j = i - 1

            while j >= 0 and heights[j] >= heights[i]:
                j = left_max[j]

            left_max[i] = j

        for i in range(n-1, -1, -1):
            j = i + 1
            while j < n and heights[j] >= heights[i]:
                j = right_max[j]
            
            right_max[i] = j
        for i in range(n):
            l = left_max[i]
            r = right_max[i]
            currHeight = heights[i] * (r-l - 1)
            maxHeight= max(currHeight,maxHeight)

        return maxHeight