class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        length = 0
        max_length =  length
        nums_dict = set(nums)
        for number in nums_dict:
            next_number = number + 1
            length = 1
            if(number - 1 not in nums_dict):
                while((next_number) in nums_dict):
                    length += 1
                    next_number += 1
                if (length >=  max_length) :
                    max_length = length
            if (max_length >= (len(nums) / 2)):
                break
        return max_length