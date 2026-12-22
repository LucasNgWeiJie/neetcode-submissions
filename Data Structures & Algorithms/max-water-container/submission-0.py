class Solution:
    def getArea(self, height1, height2, breadth) -> int:
        if height1 > height2:
            return height2 * breadth
        else:
            return height1 * breadth
    def maxArea(self, heights: List[int]) -> int:
        # 2 pointers
        left = 0
        right = len(heights) - 1
        max_area = 0
        while left < right:
            area = self.getArea(heights[left], heights[right], right - left)
            if area > max_area:
                max_area = area
            if heights[left] < heights[right]: # move whichevers shorter
                left += 1
            else:
                right -= 1
        return max_area


        