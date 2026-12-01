

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        freq= {}
        for c in s:
            freq.setdefault(c, 0)
            freq[c]+=1
        print(freq)

        for c in t :
            if c not in freq or freq[c]<=0 :
                return False
            freq[c]-=1
        return True
            

        



assert Solution().isAnagram("ab", "ba")== True
assert Solution().isAnagram("","")== True
print("woring")




# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         return sorted(s)==sorted(t)
# assert Solution().isAnagram("ab", "ba")== True
# assert Solution().isAnagram("","")== True
# print("woring")


