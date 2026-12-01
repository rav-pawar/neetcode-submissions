class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # return sorted(s)==sorted(t)
        if len(s)!= len(t):
            return False

        countS, countT= {}, {}

        for i in range(min(len(s),len(t))):
            countS[s[i]]=countS.get(s[i],0)+1
            countT[t[i]]=countT.get(t[i],0)+1
        print (countS, countT)

        for c in countS:
            if countS[c]!=countT.get(c,0):
                return False

        return True