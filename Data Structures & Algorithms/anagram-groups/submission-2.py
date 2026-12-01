from typing import List
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # give me a pseudo code
        # create a dictionary
        # iterate through the list of strings
        # sort each string
        # check if the sorted string is in the dictionary
        # if it is, append the original string to the value of the key
        # if it is not, add the sorted string as a key and the original string as a value
        # return the values of the dictionary

        anagrams = {}
        for words in strs:
            sorted_word= ''.join(sorted(words))
            if sorted_word in anagrams:
                anagrams[sorted_word].append(words)
            else:
                anagrams[sorted_word] = [words]
        
        return list(anagrams.values())
    
print(sorted("act"))
print(Solution().groupAnagrams(["act","pots","tops","cat","stop","hat"]))