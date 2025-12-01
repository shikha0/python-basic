#check if nginx process is running and restart docker service

import subprocess

#check nginx
status_nginx = subprocess.run(['systemctl','is-active','nginx'], stdout=subprocess.PIPE, stderr=subprocess.PIPE,universal_newlines=True)
print(status_nginx.stdout)