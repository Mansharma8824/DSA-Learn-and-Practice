

def Find_Sum_3_Consecutive_Element(arr,k):
    
    window_sum = sum(arr[:k])
    max_window = window_sum
    for right in range(k,len(arr)):
        window_sum -= arr[right - k]
        
        window_sum += arr[right]
        
        max_window = max(window_sum,max_window)
        
    return max_window
    
print(Find_Sum_3_Consecutive_Element([2, 1, 5, 1, 3, 2],3))