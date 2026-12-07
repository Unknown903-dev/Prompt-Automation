import ctypes
import ctypes.util
import time
from keyboard_movement import *
from commands import *
from project_directory import *

# we do this on a seperate script so claude can end and
# we can copy its prompt 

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
type_text(f"hey this is claude code im currently in a loop with you, ignore the file upload im just testing the loop tell me something inside {prompt}. I can read anything in that file, so write in the file heres my message to you. ")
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

#go back to claude and write a prompt
time.sleep(1)
Click(642.015625, 756.34375)
type_text(f"read the file on {prompt} for my prompt")


#click enter on claude code cli
time.sleep(4)
Click(642.015625, 756.34375)
press_key(ENTER)