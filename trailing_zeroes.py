#12Given an integer n, return the number of trailing zeroes in n factorial n!

#what is a trailing zero:
#Given an integer n, write a function that returns count of trailing zeroes in n!. 

#Examples : 

#Input: n = 5
#Output: 1 
#Explanation: Factorial of 5 is 120 which has one trailing 0.


#Input: n = 20
#Output: 4
#Explanation: Factorial of 20 is 2432902008176640000 which has 4 trailing zeroes.


#Input: n = 100
#Output: 24

def trailing_zeroes(n):
    count = 0
    while n >= 5:
        print(n)
        n //= 5
        print(n)
        count = n + count
    return count
        


d = trailing_zeroes(30)
print(d)