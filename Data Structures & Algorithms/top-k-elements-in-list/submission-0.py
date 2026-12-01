from typing import List
from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # give me psuedo code with nos
        # 1. count the frequency of each element


        count = Counter(nums)
        print(count)

        # 2. sort the elements based on frequency
        # 3. return the k most frequent elements

        return [x[0] for x in count.most_common(k)]
        # explain x[0]
        # x[0] is the element

        # alternate logic