#20Write a function to return the largest and the smallest number from a list.

def largest_smallest(n):
    largest = max(n)
    smallest = min(n)
    return smallest, largest
largest,smallest = largest_smallest([1,2,3,4,5])
print(largest)
print(smallest)