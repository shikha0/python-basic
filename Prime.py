#5..Write a Python program to check if a number is prime.
#prime number is which is divided by itself and 1 only
def is_prime(num):
    if num < 1:
        return "not a prime number"
    
    for i in range (2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

d = is_prime(5)
print(d)


