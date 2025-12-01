#write a python program to reverse a string word by word.

def reverse_words(s):
    # Split the string into words
    words = s.split()
    print(words)
    
    # Reverse the list of words
    reversed_words = words[::-1]
    print(reversed_words)
    # Join the reversed words back into a string
    return ' '.join(reversed_words)

# Example usage
input_string = "Hello World Python"
output_string = reverse_words(input_string)
print(f"Original string: {input_string}")
print(f"Reversed word by word: {output_string}")