#append text to a file:

def appending(file,text):
    with open(file, 'a') as f:
        f.write('\n' + text)
    return 'success'

app = appending(r'C:\Users\priyedar\Documents\python-15-07\nginx.txt', 'true')
print(app)
