class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        remMap={}
        for i,n in enumerate(nums):
            if target-n in remMap:
                return [remMap[target-n], i]
            remMap[n]=i