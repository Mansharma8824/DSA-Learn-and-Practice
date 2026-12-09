"""
Given a non-empty array of integers nums, every element appears twice except for one. 
Find that single one.

You must implement a solution with a linear runtime complexity and use only constant extra space.

Example 1:
Input: nums = [2,2,1]
Output: 1

Example 2:
Input: nums = [4,1,2,1,2]
Output: 4

Example 3:
Input: nums = [1]
Output: 1
"""

# using XOR
def singleNumber(nums):
    result = 0

    for num in nums:
        result ^= num
    return result    
        
# print(singleNumber([4,1,2,1,2]))

# using Dictionary

def DictionarySingleNumber(nums):
    frequency = {}
    
    for num in nums:
        frequency[num] = frequency.get(num,0) + 1
        
    for num, count in frequency.items():
        if count == 1:
            print(num)
    
        
DictionarySingleNumber([4,1,2,1,2]) 

    


    