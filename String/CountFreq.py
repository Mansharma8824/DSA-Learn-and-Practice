def Count_Freq_Char(String):
    frequency = {}
    for char in String:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
    return frequency

result = Count_Freq_Char("Programming")
print(result)