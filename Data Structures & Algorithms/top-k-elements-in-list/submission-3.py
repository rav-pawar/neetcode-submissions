from typing import List, Dict
from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq= Counter(nums)
        heap = []
        for num, count in freq.items():
            heapq.heappush(heap, (count, num))
            if len(heap)>k:
                heapq.heappop(heap)
        return [num for  _, num in heap]


res = Solution().topKFrequent([1,1,1,2,2,3,3,3,3,4,5,6],2)
print(res)

class Solution1:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq : Dict[int, int]= Counter(nums)

        print(freq)
        freq = sorted(freq.items(), key= lambda f: f[1], reverse=True)
        print(freq)

        return [num for num, count in freq[:k]]

res = Solution1().topKFrequent([1,1,1,2,2,3,3,3,3,4,5,6],2)
print(res)