#get cpu and memory usage of a system

import subprocess

cpu = subprocess.run(['top', '-bn1'], stdout=subprocess.PIPE, stderr=subprocess.PIPE,universal_newlines=True)
print(cpu.stdout)