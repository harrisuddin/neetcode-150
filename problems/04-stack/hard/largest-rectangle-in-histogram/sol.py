class Solution:
    def largestRectangleArea(self, heights):
        maxArea = 0
        stack = []
        heights.append(0)

        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                height = heights[stack.pop()]
                width = i - stack[-1] - 1 if stack else i
                maxArea = max(maxArea, height * width)

            stack.append(i)

        return maxArea