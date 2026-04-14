import subprocess

cmd = "powershell Get-Volume"

print(f"Running Windows Disk Check:{cmd}\n")
result = subprocess.run('dir', shell=True, capture_output=True, text=True)

if result.returncode == 0:
    print (result.stdout)

else:
    print("Error:", result.stderr)
