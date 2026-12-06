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
- go to ai desktop  Ex: open chatgpt desktop app
- Automate upload file 
- Send prompt and staged commits, and type 
commit the changes and tell me what you think if theres an issue give me a prompt to fix the issue if there no issue give me the next prompt to continue.
- scroll all the way down and copy the chat 
- open vs code or go to vs code
- paste the chat to codex
- Then continue loop we wait for hook to be triggered and it runs the script again
"""

#time.sleep(60)
#60 x 30 = 30 min 

#copy hook.json and move it to ~/.codex
copy_hook()

while True:
    x = input("head over to chatgpt desktop -> profile -> settings -> hooks \n \n accept the user config did you accept it type Y if you did")

    if x.upper() == Y:
        break
print("great now your vs code must be on left screen and your ai desktop application on right use the move and resize feature on the top left green, hover over it and select.")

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
Click(587.55859375, 689.21875)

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
    # wait 5 hours and continue
    remove_hook()
    print("Limit is less than or equal to 5, stopping the script and removing hook.")
else:
    # this is ran in the background
    stage_files()
    git_diff("/Users/name/project name")

"""
start
hook created
check usage
loop
usage finished
hook removed
end


#x, y = get_mouse_location()
#print(f"Mouse is at ({x}, {y})")
"""