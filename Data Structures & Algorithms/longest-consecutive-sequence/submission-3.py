from typing import List



class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        longest = 0
        
        for num in nums_set:
            if num -1 not in nums_set:
                cur=1
                next_num = num+1
                while next_num in nums_set:
                    cur+=1
                    next_num+=1
                longest= max(longest, cur)
        return longest







class Solution1:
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




print(Solution().longestConsecutive([1,2,22,3,4,44]))
print("--- --- ")


