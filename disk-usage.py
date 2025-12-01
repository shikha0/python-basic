import subprocess

sbn = subprocess.run(['df', '-Th'], stdout=subprocess.PIPE, stderr=subprocess.PIPE,universal_newlines=True)

print(sbn.stdout)
lines = sbn.stdout.splitlines()
headers = lines[0].split()
data = [line.split() for line in lines[1:]]
print(data)