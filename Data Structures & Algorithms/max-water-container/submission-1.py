class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        max_a = (r - l) * min(heights[l], heights[r])
        while l<r :
            curr_area = (r - l) * min(heights[l], heights[r])
            max_a = max(max_a, curr_area)
            if heights[l]<heights[r]:
                l+=1
            else:
                r-=1

        return max_a