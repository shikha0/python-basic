#Write a Python script to parse a log file (e.g., nginx.log) and count HTTP status codes (e.g., 200, 404, 500).

import os
import re
from collections import defaultdict

def logparsing(paths):
 status_counts = defaultdict(int)
 isdfile = os.path.isfile(paths)
 if isdfile:
    with open(paths, 'r') as logfile:
        for i in logfile:
            regexed = re.search(r'\s(\d{3}\s)', i)
            if regexed:
               status = regexed.group(1)
               status_counts[status] += 1
    return(dict(status_counts))
            

d = logparsing("nginx.log")
print(d)