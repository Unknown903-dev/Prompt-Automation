import ctypes
import ctypes.util
import time
from keyboard_movement import *
from commands import *


#instead of the hook running this file make it run a seperate file 
# that automates and runs this file. right now the automation conflicts 
# and gets to chaotic do the same for codex may have the same issue

prompt = "/Users/zero/Prompt-Automation/prompt.txt"
project = "/Users/zero/Prompt-Automation"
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

# copy prompt from claude cli
Click(644.4296875, 673.4296875)
type_text("/copy")
press_key(ENTER)
time.sleep(1)
press_key(ENTER)


# check if project folders is collapsed
with open('collapse_project.txt', 'r') as file: 
    for line in file:
        current_string = line.strip().upper()
    collapse = current_string

if collapse == False:
    click(474.59375, 546.16796875)
    type_text('echo "True" > collapse_project.txt')
    # collapse projects if any created
    Click(806.390625, 318.8203125)

#click claude chat bubble
Click(929.63671875, 54.0546875, clicks=2)

#click recent chat and claude text box
time.sleep(2)
Click(827.69140625, 423.5390625)
time.sleep(2)
Click(1107.9921875, 827.6796875)
time.sleep(1)

#click add file on claude desktop application
Click(1016.0859375, 873.46875)
time.sleep(2)
Click(1064.25, 677.078125)
time.sleep(2)
Click(936.4609375, 322.77734375)

# click desktop folder and click 0-task-instance-review.patch
time.sleep(2)
Click(675.1484375, 402.5703125)
time.sleep(3)
Click(872.98046875, 322.48046875)
time.sleep(2)
press_key(ENTER)


#click claude text input box paste claude response and write a prompt
Click(1098.8359375, 835.96484375)
time.sleep(1)
#type_text("you are currently in a loop with claude cli, claude cli can see your entire response tell me what you think, if theres any issue give claude cli a prompt to fix the issue if theres no issue give me the next prompt to continue, if you have any questions and unsure just do what you reccomend and ill try to resolve it later remind me when i ask for a summary ")
type_text(f"you are currently in a loop with claude code, ignore the file upload im just testing the loop tell claude code something inside {prompt}. Claude code can read anything in that file, so write in the file this is what claude code said to you. ")
paste()
time.sleep(1)
press_key(ENTER)

# 5min = 300 = 60 x 5
# we need to wait for claude to finish there response
#time.sleep(300)
time.sleep(20)

#go to claude desktop and scroll all the way down
Click(1149.89453125, 872.453125)
scroll_down(times=200)

#copy claude desktop response sometime the ui move so these are the most common
Click(1019.66015625, 633.80078125)
Click(1021.3203125, 482.53125)

#go back to claude and paste response
time.sleep(1)
Click(642.015625, 756.34375)
type_text(f"read the file on {prompt} for my prompt")
time.sleep(1)
press_key(ENTER)