def find_largest(arr):
    if len(arr) < 2:
        return False
    largest = arr[0]
    
    for num in arr:
        if num > largest:
            largest = num
            
    second_largest = None
    
    for num in arr:
        if num != largest:
            if second_largest is None or num > second_largest:
                second_largest = num
            
    return largest, second_largest

print(find_largest([10, 5, 20, 8, 20, 15]))