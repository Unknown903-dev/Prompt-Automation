import ctypes
import ctypes.util
import time
from shared.keyboard_movement import *
from shared.commands import *
from config import *

"""
x check status limit
x if limit is reached, stop
x if not, Stage all files with command
x Generate file of staged files with command
x go to ai desktop  Ex: open chatgpt desktop app
x Automate upload file 
x Send prompt and staged commits, and type 
commit the changes and tell me what you think if theres an issue give me a prompt to fix the issue if there no issue give me the next prompt to continue.
x scroll all the way down and copy the chat 
x open vs code or go to vs code
x paste the chat to codex
x Then continue loop we wait for hook to be triggered and it runs the script again
"""

# check if the user wants to run this file
with open('run_file.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    run_file = current_string

if run_file.upper() != "TRUE":
    exit()


# click status and usage buttons on ai desktop
Click(847.34765625, 875.85546875, clicks=2)
time.sleep(2)
Click(810.23046875, 644.60546875)
time.sleep(2)

# copy and past the percentage of the 5 hour limit 
Click(1378.16796875, 338.70703125, clicks=2)
time.sleep(1)
copy()
time.sleep(1)

#middle terminal coordinates
Click(468.5078125, 701.84375)

# echo "whatever limit_number" > limit.txt
type_text('echo "')
paste()
time.sleep(1)
type_text('" > limit.txt')
time.sleep(1)

press_key(ENTER)

time.sleep(5)

with open('limit.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    limit = current_string


# check if 90% have been used
if int(limit) >= 90:
    exit()
else:
    # this is ran in the background
    stage_files(project)
    #replace this with the directory of the project you are working on
    git_diff(project)

#click off of usage limit
Click(1418.86328125, 110.390625)
time.sleep(1)
Click(1418.86328125, 110.390625)

Click(303.09765625, 669.86328125)
type_text("python3 -m claude.continue-claude")
press_key(ENTER)
