from typing import List



class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        res = [1]*len(nums)

        for i in range(len(nums)):
            for j in range(len(nums)):
                if i !=j:
                    res[i]*=nums[j]
                


        return res


res = Solution().productExceptSelf([1,2,3,4,5,6])
print(res)

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [[1]*3 for i in range(3)]
        print(res)

        res = [1]*len(nums)

        prefix= 1
        for i in range(len(nums)):
            res[i]*=prefix
            prefix*= nums[i]
            print(prefix)
        suffix =1
        for i in range(len(nums)-1,-1,-1):
            res[i]*=suffix
            suffix*=nums[i]
            print(suffix)
        return res


res = Solution().productExceptSelf([1,2,3,4,5,6])
print(res)