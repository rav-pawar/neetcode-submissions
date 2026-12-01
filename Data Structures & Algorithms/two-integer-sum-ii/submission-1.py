from typing import List

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        nums = numbers
        for i in range(n):
            for j in range(i+1, n):
                print(i,j,nums[i],nums[j])
                if target== nums[i]+nums[j]:
                    return[i+1,j+1]
                
print(Solution().twoSum([1,2,3,4], 3))
print("---")
print(Solution().twoSum([2,3,4], 6))