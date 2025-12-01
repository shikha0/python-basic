#write a program to copy content from one file to anther file

import shutil

source = r'C:\Users\priyedar\Documents\python-14-07\nginx.log'
dest = r'C:\Users\priyedar\Documents\python-14-07\shikha.txt'

shutil.copyfile(source, dest)
