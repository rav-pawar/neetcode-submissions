class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        return sorted(s)==sorted(t)
assert Solution().isAnagram("ab", "ba")== True
assert Solution().isAnagram("","")== True
print("woring")
