from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complement_index = {}
        for i, val in enumerate(nums):
            if target- nums[i] in complement_index:
                return [complement_index[target-nums[i]], i]
            complement_index[nums[i]]=i
        return []
        
from typing import List

class Solution1:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        for i in range(n):
            for j in range(i+1, n):
                if nums[i]+nums[j]==target:
                    return [i,j]
        return []
    
#assert Solution().twoSum([1,1],2)== True
#assert Solution().twoSum([1,2,3,4],22)== False