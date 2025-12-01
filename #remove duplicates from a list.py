#remove duplicates from a list

testt = [1,1,5,7,8,9,10,10,5,4,3,2]
newlst = []
for i in testt:
    if i in newlst:
        print("this already exist")
    else:
        newlst.append(i)
newlst.sort()
print(newlst)

