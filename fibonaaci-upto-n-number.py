def fibonacci_series(n):
    """Generate and print Fibonacci series up to n terms."""
    # First two terms
    a, b = 0, 1
    
    # Check if the number of terms is valid
    if n <= 0:
        print("Please enter a positive integer")
    elif n == 1:
        print("Fibonacci sequence up to", n, "term:")
        print(a)
    else:
        print("Fibonacci sequence up to", n, "terms:")
        for _ in range(n):
            print(a, end=" ")
            a, b = b, a + b

# Get input from user
n_terms = int(input("Enter the number of terms: "))

# Call the function
fibonacci_series(n_terms)