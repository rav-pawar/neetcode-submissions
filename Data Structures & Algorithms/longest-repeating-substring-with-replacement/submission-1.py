from collections import defaultdict

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        counts= defaultdict(int)
        longest=0
        maxcounts=0

        for i in range(len(s)):
            counts[s[i]]+=1
            #maxcounts = max(counts.values())
            maxcounts = max(maxcounts, counts[s[i]])

            while i-l+1-maxcounts> k:
                counts[s[l]]-=1
                l+=1
            
            longest = max(longest, i-l+1)
            print(s[l:i],longest, i-l+1)
        return longest
    


print(Solution().characterReplacement("XYYX",2))
print(Solution().characterReplacement("AAABABB",1))


