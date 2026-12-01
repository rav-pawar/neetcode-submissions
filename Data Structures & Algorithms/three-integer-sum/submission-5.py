from typing import List

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []

        print(nums)

        for i in range(n-2):
            l= i+1
            r= n-1
            if i>0 and nums[i-1]==nums[i]:
                continue

            while l<r:
                

                print(i,l,r)
                total=  nums[i]+ nums[l]+ nums[r]
                if total ==0:
                    res.append([ nums[i], nums[l], nums[r]])
                    l+=1
                    r-=1
                    while l<r and nums[l-1]==nums[l]:
                        l+=1
                    
                    while l<r and nums[r+1]==nums[r]:
                        r-=1
                elif total<0:
                    l+=1
                else:
                    r-=1
        return res

print(Solution().threeSum([-1,0,1,2,-1,-4]))
print(Solution().threeSum([0,0,0]))