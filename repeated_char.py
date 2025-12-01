#19Write a function to remove the repeated occurrence of characters from a string.

def remove_duplicates(input_string):
    seen = set()  # A set to keep track of seen characters
    result = []   # List to store the result string without duplicates

    for char in input_string:
        if char not in seen:
            result.append(char)
            seen.add(char)

    return ''.join(result)

d = remove_duplicates("hellos")
print(d)
