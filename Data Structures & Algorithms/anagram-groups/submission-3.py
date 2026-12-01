class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res : Dict[str, List[str]]= {}

        for s in strs:
            key= "".join(sorted(s))
            if key not in res:
                res[key] = []
            res[key].append(s)

        g = []
        for k in res:
            g.append(res[k])
        return g