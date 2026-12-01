from typing import List

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        print(nums)
        longest = 0
        cur = 0
        for i in range(len(nums)):
            if i == 0 :
                cur=1
                continue
            if nums[i]==nums[i-1]:
                continue
            if nums[i]-1==nums[i-1]:
                cur +=1
            else:
                longest=max(longest, cur)
                cur=1
        longest=max(longest, cur)
        return longest




#print(Solution().longestConsecutive([1,2,22,3,4,44]))


