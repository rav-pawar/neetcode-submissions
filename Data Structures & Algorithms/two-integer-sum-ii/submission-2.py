from typing import List

class Solution1:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        n = len(numbers)
        nums = numbers
        for i in range(n):
            for j in range(i+1, n):
                print(i,j,nums[i],nums[j])
                if target== nums[i]+nums[j]:
                    return[i+1,j+1]
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # numbers.sort()
        print(numbers)
        left =0
        right= len(numbers)-1

        while left<right:
            total=numbers[left]+numbers[right]
            if total== target:
                return [left+1, right+1]
            if total<target:
                left+=1
            else:
                right-=1
        return []
                
print(Solution().twoSum([111,2,3,4], 5))
print("---")
print(Solution().twoSum([222,3,4], 7))