def find_lenght_of_last_world(string):
    last = len(string)-1
    count = 0 
    while last >= 0 and  string[last] == " ":
        last -= 1
        
    while last >= 0 and  string[last] != " ":
        count +=1 
        last -= 1
             
    return count
        
result = find_lenght_of_last_world("  fly me   to   the moon  ")
print(result)
    
    