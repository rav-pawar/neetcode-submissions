from typing import List # this is hint for type of input

class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        def sol1(nums):
            for i in range(len(nums)):
                for j in range(len(nums)):
                    if nums[i] == nums[j] and i != j:
                        return True
            return False
        
        def sol2(nums):
            # use sorting
            nums.sort()
            for i in range(len(nums)-1):
                if nums[i] == nums[i+1]:
                    return True
                
            return False
        

        return sol2(nums)