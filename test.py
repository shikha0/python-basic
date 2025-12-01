import subprocess as sb
out = sb.run(['docker','ps',' -aq','--filter','status'], shell=True)
for i in out:
    sb.run(['docker','rm',i])
print(out)