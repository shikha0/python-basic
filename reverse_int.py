#17 Write a program to reverse an integer in Python.

def inp_intg(i):
    new_value = 0
    while i > 0:
     divi = i % 10
     new_value = new_value*10 + divi
     i = i // 10
    return new_value

d = inp_intg(67)
print(d)