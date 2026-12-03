"""
Count Vowels and Consonants

Input: "hello world"
Vowels: 3
Consonants: 7

"""

def Count_Vowles_Consonats(String):
    Vowels = 0
    Consonants = 0
    for char in String.lower():
        if char in "aeiou":
            Vowels +=1
        elif char.isalpha():
            Consonants +=1
        
    return Consonants, Vowels


c, v =  Count_Vowles_Consonats("helLo World")
print(c , v)