"""
Given an integer array nums, 
return true if any value appears at least twice in the array, 
and return false if every element is distinct.

Example 1:
Input: nums = [1,2,3,1]
Output: true

Explanation:
The element 1 occurs at the indices 0 and 3.

Example 2:
Input: nums = [1,2,3,4]
Output: false

Explanation:
All elements are distinct.
"""

# Using Brute Force
def containsDuplicateBrouteForce(nums):
    n = len(nums)
    for i in range(n):
        for j in range(i+1, n):
            if nums[j] == nums[i]:
                return True
            
    return False


# using frequency
def containsDuplicate(nums):
    frequency = {}
    for num in nums:
       frequency[num] = frequency.get(num,0)+1
       if frequency[num] > 1:
           return True
    return False         
            
    
# containsDuplicate([1,2,3,1])
# result = containsDuplicate([1,2,3])
# print(result)
broute_fource_result = containsDuplicateBrouteForce([1,2,3])
print(broute_fource_result)
    
    
    