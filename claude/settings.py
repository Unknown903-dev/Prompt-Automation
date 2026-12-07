import ctypes
import ctypes.util
import time
from shared.keyboard_movement import *
from shared.commands import *

while True:
    user = int(input("\n\nMAKE SURE TO REPLACE YOUR_NAME in claude/settings.json before you copy, you can type pwd to see yours.\n\ntype 1 to copy claude/settings.json and move to proper directory \n\n type 2 to remove claude/settings.json\n\n"))
    if user == 1:
        copy_hook(2)
        print("settings.json has been created")
        break
    elif user == 2:
        remove_hook(2)
        print("settings.json has been removed")
        break
    else:
        continue
