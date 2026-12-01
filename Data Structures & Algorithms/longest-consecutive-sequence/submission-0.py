
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # give me pseudo code 
        # 1. create a set of nums
        # 2. iterate through the set
        # 3. for each number, check if the number - 1 is in the set
        # 4. if not, then this is the start of a new sequence  
        # 5. keep track of the length of the sequence
        # 6. return the max length of the sequence
        
        num_set = set(nums)
        max_length = 0
        for num in num_set:
            if num - 1 not in num_set:
                length = 1
                while num + 1 in num_set:
                    num += 1
                    length += 1
                max_length = max(max_length, length)
        return max_length
    