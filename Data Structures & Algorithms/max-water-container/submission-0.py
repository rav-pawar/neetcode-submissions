from typing import List

class Solution:
    def maxArea(self, heights: List[int]) -> int:
        i,j = 0, len(heights)-1
        best =0

        while i<j:
            cur= min(heights[i],heights[j])*(j-i)
            best=max(best,cur)
            if heights[i] > heights[j]:
                j-=1
            else:
                i+=1
        return best
    
print(Solution().maxArea([1,7,2,5,4,7,3,6]))