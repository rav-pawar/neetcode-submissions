from typing import List, Dict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_group : Dict[str:List[str]]= defaultdict(list)

        for s in strs:
            key = ''.join(sorted(s))
            ana_group[key].append(s)
        print(ana_group)

        return list(ana_group.values())