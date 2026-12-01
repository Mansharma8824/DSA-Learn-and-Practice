def reverseString(string):
    first = 0
    last = len(string) -1
    while(first < last):
        tmp = string[first]
        string[first] = string[last]
        string[last] = tmp
        first +=1
        last -=1
    return string
    
print(reverseString(["h","e","l","l","o"]))