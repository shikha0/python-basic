#21write a function  print only the items with an odd value of less than 45.
def print_odd_values_less_than_45(my_dict):
    dicting = {}
    for key, value in my_dict.items():
        if value % 2 != 0 and value < 45:
            dicting[key] = value
    return dicting

d = print_odd_values_less_than_45({
    'a': 23,
    'b': 42,
    'c': 17,
    'd': 56,
    'e': 33,
    'f': 44,
    'g': 19
})
print(d)