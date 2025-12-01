#18 Write a function to remove duplicate elements from a list.

def remove_duplicates(i):
    x = list(set(i))
    return x

d = remove_duplicates([1,2,2,5,5,7,8,9])
print(d)
