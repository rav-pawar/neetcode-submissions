from typing import List, Dict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        key_group: Dict[tuple,List[str]]= dict()
        print(key_group)
        for st in strs:
            sorted_str= tuple(sorted(st))
            key_group.setdefault(sorted_str, [])
            key_group[sorted_str].append(st)
        print(list(key_group.values()))
        return list(key_group.values())
