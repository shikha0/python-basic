#remove duplicates from a string
string = "hello"
lst = []
for i in string:
    if i in lst:
        print("its alreay there")
    else: 
        lst.append(i)
print(lst)