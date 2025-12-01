#14Write a program to find the second-highest number in a list.

def second_highest(number):
    k =  sorted(number)
    return k[-2]

d = second_highest([1,3,6,9])
print(d)
