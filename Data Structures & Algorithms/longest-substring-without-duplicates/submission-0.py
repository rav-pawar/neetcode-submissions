from typing import Set, List
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0,0
        chars: Set[str]=set()

        long= 0
        for c in s:
            print(chars)
            if c not in chars:
                chars.add(c)
            else:
                long = max(long, len(chars))
                print("  ", l, s[l], s)
                while s[l] != c:
                    print("    ", l, s[l], s)
                    chars.remove(s[l])
                    l+=1
                chars.remove(c)
                l+=1
                chars.add(c)
        return max(long,len(chars))

print(Solution().lengthOfLongestSubstring("abcabcbb"))
