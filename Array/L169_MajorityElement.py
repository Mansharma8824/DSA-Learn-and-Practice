"""
Given an array nums of size n, return the majority element.

The majority element is the element that appears more than ⌊n / 2⌋ times. 
You may assume that the majority element always exists in the array.

Example 1:
Input: nums = [3,2,3]
Output: 3

Example 2:
Input: nums = [2,2,1,1,1,2,2]
Output: 2
"""

# using Dictionary 

def DictionanyMejorityElem(arr):
    frequency = {}
    majority_count = len(arr)//2
    for num in arr:
        frequency[num] = frequency.get(num,0) + 1
    
    for num, count in frequency.items():
        if count > len(arr)//2:
            return num
        

# nums = [3,2,3]
# nums = [2,2,1,1,1,2,2]
nums = [3,5,7,2,3,5,8,5,8,6,5,1,5,9,5]
print(DictionanyMejorityElem(nums) )  