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

if run_file.upper() != "TRUE":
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
if int(limit) <= 1:
    exit()
else:
    # this is ran in the background
    stage_files("/Users/zero/work-tracker")
    #replace this with the directory of the project you are working on
    git_diff("/Users/zero/work-tracker")

# copy prompt from codex cli
Click(618.6953125, 789.05078125)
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
    click(474.59375, 546.16796875)
    type_text('echo "True" > collapse_project.txt')
    # collapse projects if any created
    Click(868.05859375, 214.7578125)


#click recent chat
time.sleep(2)
Click(845.61328125, 289.984375)
time.sleep(2)

#click add file on chatgpt desktop application
Click(1062.4453125, 859.546875)
time.sleep(1)
Click(1133.38671875, 504.49609375)
time.sleep(2)

# click desktop folder and click 0-task-instance-review.patch
Click(674.53515625, 408.0859375)
time.sleep(2)
Click(897.9609375, 320.39453125)
time.sleep(2)
press_key(ENTER)

#click chatgpt text input box paste codex response and write a prompt
Click(1177.9921875, 852.3359375)
time.sleep(1)
type_text("say hello to codex ignore the file upload im just testing the workflow ")
#type_text("you are currently in a loop with codex, codex can see your entire response tell me what you think, if theres any issue give codex a prompt to fix the issue if theres no issue give me the next prompt to continue, if you have any questions and unsure just do what you reccomend and ill try to resolve it later remind me when i ask for a summary ")
paste()
time.sleep(1)
press_key(ENTER)

# 5min = 60 x 5
# we need to wait for chatgpt to finish there response
#time.sleep(300)
time.sleep(20)

#go to chatgpt desktop and scroll all the way down
Click(1193.484375, 889.94921875)
time.sleep(1)
press_key(RIGHT)
time.sleep(3)
press_command_key(DOWN)
press_command_key(DOWN)
press_command_key(DOWN)
time.sleep(1)

#copy chatgpt desktop response
Click(1051.4921875, 716.6953125)

#go back to codex and paste response
time.sleep(1)
Click(640.265625, 739.7265625)
paste()
