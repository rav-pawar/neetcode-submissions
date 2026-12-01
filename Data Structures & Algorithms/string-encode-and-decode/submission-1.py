
class Solution:

    def encode(self, strs: List[str]) -> str:
        return ''.join(str(len(s)) + '#' + s for s in strs)
    def decode(self, s: str) -> List[str]:
        # give me psuedo code for this with nos
        # 1. create a list to store the strings
        # 2. iterate over the string
        # 3. get the number of characters to read
        # 4. read the number of characters
        # 5. append the string to the list
        # 6. return the list
        res = []
        i = 0
        while i< len(s):
            j = i
            while s[j] != '#':
                j += 1
            print(s[i:j])
            res.append(s[j+1:j+1+int(s[i:j])])
            i = j + 1 + int(s[i:j])
        return res