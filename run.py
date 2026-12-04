import ctypes
import ctypes.util
import time
from keyboard_movement import *
from commands import *
"""
x check status limit
- if limit is reached, stop
- if not, Stage all files with command
- Generate file of staged files with command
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
paste()

#note: doesnt work it conflicts we need to send the number to a file instead
# echo "whatever limit_number" > limit.txt
limit = int(input("Enter the limit: "))
press_key(ENTER)


# check if limit is less than or equal to 5
if limit <= 5:
    # wait 5 hours and continue
    print("Limit is less than or equal to 5, stopping the script.")
    exit()

print("higher then 5")

#x, y = get_mouse_location()
#print(f"Mouse is at ({x}, {y})")