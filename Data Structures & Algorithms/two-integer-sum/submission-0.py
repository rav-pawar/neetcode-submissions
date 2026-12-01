from typing import List
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        dict= {}
        for i in range(len(nums)):
            if target - nums[i] in dict:
                return [dict[target-nums[i]], i]
            else:
                dict[nums[i]]=i
        return []
print(Solution().twoSum([2, 7, 11, 15], 9))
print(Solution().twoSum([3, 2, 4], 6))