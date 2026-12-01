from collections import defaultdict

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        freq = defaultdict(int)
        for c in s1:
            freq[c]+=1
        print(freq)

        l=0
        freq2 = defaultdict(int)
        for r in range(len(s2)):
            print(r, l, r-l+1, len(s1) )
            # if r-l+1 <= len(s1):
            print("adding", s2[r])
            freq2[s2[r]]+=1
            if r-l+1 > len(s1):
                freq2[s2[l]]-=1
                if freq2[s2[l]] ==0:
                    del freq2[s2[l]]
                l+=1
            if r-l+1 == len(s1):
                if freq== freq2:
                    return True
            print(r, r-l+1 , len(s1))
            print(r, freq2, freq)
            print()
        return False



print(Solution().checkInclusion("abc","lacbieie"))
