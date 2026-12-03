arr = [10, 5, 25, 8, 2, 18]
lastgest = arr[0]
smallest = arr[0]
for num in arr:
    if num > lastgest:
        lastgest = num
        
    if num < smallest:
        smallest = num
        
print(lastgest)
print(smallest)
            
            