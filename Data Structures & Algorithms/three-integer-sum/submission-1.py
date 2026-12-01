
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # give me pseudo code with steps
        res = set()
        # sort the list
        nums.sort()

        prev = None
        for i, n in enumerate(nums):
            # find two numbers that sum to -n
            # if found, add to result
            # if not found, continue
            print(i, n)
            if n == prev:
                continue
            prev = n
            for j in range(i+1, len(nums)):
                prev2 = None
                for k in range(j+1, len(nums)):
                    if nums[k] == prev2:
                        continue
                    prev2 = nums[k]
                    if nums[j] + nums[k] == -n:
                        print(nums[j], nums[k])
                        res.add((n, nums[j], nums[k]))
        # convert set to list
        res = [list(r) for r in res]
        

        return res
    