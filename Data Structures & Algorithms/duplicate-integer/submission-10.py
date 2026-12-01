from typing import List 
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for val in nums:
            if val in seen:
                return True
            seen.add(val)
        return False

assert True == Solution().hasDuplicate([1,1,2,3,4])
assert False == Solution().hasDuplicate([1,2,3,4])

