class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s)-1

        while left<right:
            print(s[left].lower(), s[right].lower())
            if (not s[left].isalnum()):
                left+=1
                continue
            if (not s[right].isalnum()):
                right-=1
                continue
            if s[left].lower() == s[right].lower():
                left+=1
                right-=1
            else:
                return False
        return True
    
print(Solution().isPalindrome("Was it a car or a cat I saw?"))
print(Solution().isPalindrome("0P"))