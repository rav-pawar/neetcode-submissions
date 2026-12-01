from typing import List, Dict
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq : Dict[int, int]= Counter(nums)

        print(freq)
        freq = sorted(freq.items(), key= lambda f: f[1], reverse=True)
        print(freq)

        return [num for num, count in freq[:k]]

res = Solution().topKFrequent([1,1,1,2,2,3,3,3,3,4,5,6],2)
print(res)