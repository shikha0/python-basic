#check if a no. is prime

def primeno(num):
    if num < 1:
        return "not a prime no"

    for i in range(2, int(num**0.5)+1):   
        if num % i ==0:
           return "this is not a prime number"
        else:
           return "this is a prime no."

d = primeno(8)
print(d)
