
def can_count(VARU):
    vowels = "aeiouAEIOU"  # Include both lowercase and uppercase vowels
    vowel_count = 0
    consonant_count = 0
    
    # Iterate through each character in the string
    for i in VARU:
        if i.isalpha():  # Check if the character is an alphabet
            if i in vowels:
                vowel_count += 1
            else:
                consonant_count += 1
    
    return vowel_count, consonant_count

d = can_count("varuI")
print(d)