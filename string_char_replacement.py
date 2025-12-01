#16Write a function that will take a string and a character as arguments and check if the character is present in the string then it will be replaced with a “*”.
#defining

def string_char(line, char):
    for char in line:
        pass
    return line.replace(char, '*')
    

d = string_char("hellome", "m")
print(d)