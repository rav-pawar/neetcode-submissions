
from typing import List
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        forward = [1]*len(nums)
        backward = [1]*len(nums)

        for i in range(len(nums)-1):
            forward[i+1] = forward[i]*nums[i]
        for i in range(len(nums)-1, 0, -1):
            backward[i-1] = backward[i]*nums[i]

        return [forward[i]*backward[i] for i in range(len(nums))]
        
class Solution2:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = [1]*len(nums)
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i!=j:
                    res[i] *= nums[j]
        return res