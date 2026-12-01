from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # groups = defaultdict(list)
        groups = {}

        for s in strs:
            print(''.join(sorted(s)))
            # groups[''.join(sorted(s))].append(s)
            groups.setdefault(''.join(sorted(s)),[]).append(s)
        
        print(groups)
        return list(groups.values())