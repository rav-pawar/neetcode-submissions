from collections import defaultdict


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        countS, countT= defaultdict(int),defaultdict(int)
        for c in s:
            countS[c]+=1
        for c in t:
            countT[c]+=1
        print(countS, countT)

        if len(countS)!=len(countT):
            return False
        for key in countS:
            if countS[key]!=countT[key]:
                return False
        return True
        

sol = Solution()
sol.isAnagram("anagram", "nagaram")
