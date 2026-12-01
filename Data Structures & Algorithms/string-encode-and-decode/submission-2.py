from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:
        # abc# \ gg -> abc\##\\#gg
        res = ""
        for s in strs:
            res="#".join([res,s.replace("\\", "\\\\").replace("#", "\\#")])
        return res

    def decode(self, s: str) -> List[str]:
        
        i=0
        n = len(s)
        res = []
        word=""
        while i < n :
            if s[i] == "\\":
                word+=s[i+1]
                i+=2
            elif s[i]=="#":
                res.append(word)
                word=""
                i+=1
            else:
                word+=s[i]
                i+=1
        res.append(word)
        return res[1:]

e= Solution().encode(["abc#", "\\", "gg"])
print(e)
d = Solution().decode(e)
print(d)