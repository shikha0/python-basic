#6Write a Python program to find the common elements between two lists.

def common_elements(list1, list2):
    list3 = []
    for i in list1:
        if i in list2:
            list3.append(i)
    return list3

d = common_elements([1,4,7,9],[2,4,6,7,8])
print(d)