def Remove_Duplicate_String(String):
    seen = set()
    result = []
    
    for word in String:
        if word not in seen:
            seen.add(word)
            result.append(word)
            
    return "".join(result)

print(Remove_Duplicate_String("Programming"))