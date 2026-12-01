from typing import List
from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: Create a frequency dictionary
        frequency = {}
        for num in nums:
            if num in frequency:
                frequency[num] += 1
            else:
                frequency[num] = 1
        
        # Step 2: Sort the elements based on frequency
        sorted_freq = sorted(frequency, key=lambda x: frequency[x], reverse=True)
        # sorted_freq = sorted(frequency.items(), key=lambda x: x[1], reverse=True)
        print(sorted_freq)
        # Step 3: Extract the top k frequent elements
        top_k = [item for item in sorted_freq[:k]]
        
        return top_k


class Solution1:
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