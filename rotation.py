import subprocess
import re

OUTPUT = "eDP-1"

result = subprocess.run(["kscreen-doctor", "-o"], capture_output=True, text=True)
lines = result.stdout.splitlines()

flag = False
rotation = None

ansi_escape = re.compile(r'\x1B\[[0-?]*[ -/]*[@-~]')

for line in lines:
    if f"Output: " in line and OUTPUT in line:
        flag = True
    elif flag and "Rotation:" in line:
        clean_line = ansi_escape.sub("", line)
        rotation = int(clean_line.split(":")[1].strip())
        break

if rotation is None:
    print(f"Could not detect a valid rotation for {OUTPUT}")
    exit(1)

if rotation == 1:
    subprocess.run(["kscreen-doctor", f"output.{OUTPUT}.rotation.left"])
elif rotation == 2:
    subprocess.run(["kscreen-doctor", f"output.{OUTPUT}.rotation.normal"])
else:
    print(f"Error rotation={rotation})")
