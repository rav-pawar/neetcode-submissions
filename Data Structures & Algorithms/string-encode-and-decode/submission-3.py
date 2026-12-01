from typing import List
class Solution:
    def encode(self, strs: List[str]) -> str:
        # abc# \ gg -> abc\##\\#gg
        strs = [str(len(s))+"#"+s for s in strs]
        print (strs)
        return "".join(strs)

    def decode(self, s: str) -> List[str]:
        res = []
        no= ""
        i=0
        while i < len(s):
            if s[i]== "#":
                print(">"+no+"<")
                res.append(s[i+1:i+1+int(no)])
                i+=int(no)+1
                no=""
            else:
                no+=s[i]
                i+=1
        return res

e= Solution().encode(["abc#", "\\", "gg"])
print(e)
d = Solution().decode(e)
print(d)

class Solution1:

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

e= Solution1().encode(["abc#", "\\", "gg"])
print(e)
d = Solution1().decode(e)
print(d)