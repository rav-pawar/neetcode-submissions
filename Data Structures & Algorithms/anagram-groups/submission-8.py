from typing import List, Dict
from collections import defaultdict, Counter

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_group : Dict[tuple,List[str]]= defaultdict(list)

        for s in strs:
            freq = [0]*26
            for c in s:
                freq[ord(c)-ord('a')] +=1 

            ana_group[tuple(freq)].append(s)
        print(ana_group)

        return list(ana_group.values())

if __name__ == "__main__":
    res = Solution().groupAnagrams(["a","a"])
    print(res)
    # assert group_anagrams_optimal(["a","a"])==[['a','a']]

