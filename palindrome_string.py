#Question 1: Write a Python program to check if a string is a palindrome.
#what is a paindrome ---- MAMAM is a palindrome number
def is_palindrome(string):
    reversed_string = string[::-1]
    if string == reversed_string: 
      return True
    else:
        return False

d = is_palindrome("Deepak")
print(d)
    