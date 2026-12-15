class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)
        left  = 0
        right = n-1
        maxarea = 0
        while left < right:
            width = right - left

            if height[left] < height[right]:
                h = height[left]
                left += 1
            else:
                h = height[right]
                right -= 1
            area = width * h

            if area > maxarea:
                maxarea = area
        return maxarea