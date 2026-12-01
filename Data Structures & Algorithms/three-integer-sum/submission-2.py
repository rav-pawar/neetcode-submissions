class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        nums.sort()

        for i, n in enumerate(nums):
            for j in range(i+1, len(nums)):
                for k in range(j+1, len(nums)):
                    if nums[j] + nums[k] == -n:
                        print(nums[j], nums[k])
                        res.add((n, nums[j], nums[k]))
        res = [list(r) for r in res]

        return res