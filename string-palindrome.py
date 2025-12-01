#write a program to check if string is palindrome. palindrome is the one which is same in reading/writing from left or right. MADAM

string1 = "MADAM"
stringrev =  string1[::-1]

if string1==stringrev:
    print("they are same")

else:
    print("they are not same")
