#Question 4: Write a Python program to reverse a string.
def is_reverse(string):
    rev_string = string[::-1]
    return  rev_string

d = is_reverse("Hello")
print(d)
