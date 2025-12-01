# Write a Python program to find the largest element in a list.
def  is_largest(number):
     largest = number[0]
     for i in number:
        if i > largest:
            largest = i
     return largest

d = is_largest([121,5,6,43,2])
print(d)
