#11 From a dictionary, print only the items with an odd value of less than 45.

import ast
inp = input("Enter your dictionary")
inp_dict = ast.literal_eval(inp)
print(inp)
for k,v in inp_dict.items():
    if v < 45:
        print(v)