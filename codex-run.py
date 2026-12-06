import ctypes
import ctypes.util
import time
from keyboard_movement import *
from commands import *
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

if run_file != "TRUE":
    exit()


# click status and usage buttons on ai desktop
Click(760.078125, 830.86328125)
time.sleep(2)
Click(852.55078125, 829.8515625)
time.sleep(2)

# copy and past the percentage of the 5 hour limit 
Click(1394.18359375, 580.57421875, clicks=2)
time.sleep(1)
copy()

#terminal coordinates
Click(510.55078125, 608.7265625)

# echo "whatever limit_number" > limit.txt
type_text('echo "')
paste()
type_text('" > limit.txt')
time.sleep(1)

press_key(ENTER)

time.sleep(5)

with open('limit.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    limit = current_string


# check if limit is less than or equal to 5
if int(limit) <= 5:
    exit()
else:
    # this is ran in the background
    stage_files()
    #replace this with the directory of the project you are working on
    git_diff("/Users/zero/Prompt-Automation")

# copy prompt from codex cli
Click(632.70703125, 675.62890625)
type_text("/copy")
press_key(ENTER)
time.sleep(1)
press_key(ENTER)

# click home chatgpt desktop
Click(759.4296875, 98.36328125)

# check if project folders is collapsed
with open('collapse_project.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    collapse = current_string

if collapse == False:
    type_text('echo "True" > collapse_project.txt')
    # collapse projects if any created
    Click(868.05859375, 214.7578125)

#click recent chat
Click(883.09765625, 290.58984375)

#click chatgpt text input box paste codex response
Click(1177.9921875, 852.3359375)
paste()

#click add file on chatgpt desktop application
Click(1062.4453125, 859.546875)
Click(1150.1328125, 529.66015625)

# click desktop folder and click 0-task-instance-review.patch
Click(674.53515625, 408.0859375)
Click(845.078125, 321.38671875)
press_key(ENTER)

#go to chatgpt desktop and scroll all the way down
Click(1254.46875, 86.90234375)
press_command_key(DOWN)
press_command_key(DOWN)

#copy chatgpt desktop response
Click(1053.8984375, 740.7734375)

#go back to codex and paste response
Click(640.265625, 739.7265625)
paste()
