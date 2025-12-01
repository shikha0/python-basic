#10 Take a sentence as input and print only the words that start with “s” in the sentence.

inp = input("ENter the line: ")

lines = inp.split()
for i in lines:
    if i.lower().startswith('s'):
        print(i)