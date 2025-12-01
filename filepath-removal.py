#delete old files greater than 7 days:

import os
from datetime import datetime 

def deletefiles(dir, days):

    days = 1
    old_files = []
    cutoff_time = time.time() - (days * 24 * 60 * 60)
    files = os.listdir(path)
   
    for i in files:
         fullpath = os.path.join(dir,i)
         if os.path.isfile(fullpath):
           gettime = os.path.gettime(fullpath)
           if gettime < cutoff_time:
              os.remove(filepath)
    return "success"