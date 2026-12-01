# class Solution:
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        groups = defaultdict(list)

        for s in strs:
            print(''.join(sorted(s)))
            groups[''.join(sorted(s))].append(s)
        
        print(groups)
        return groups.values()