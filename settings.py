import ctypes
import ctypes.util
import time
from keyboard_movement import *
from commands import *

while True:
    user = int(input("MAKE SURE TO REPLACE YOUR_NAME in settings.json before you copy, you can type pwd to see yours.\n\ntype 1 to copy settings.json and move to proper directory \n\n type 2 to remove settings.json to use so program no longer runs"))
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