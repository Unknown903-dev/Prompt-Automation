import ctypes
import ctypes.util
import time
from keyboard_movement import *
from commands import *

while True:
    user = input("MAKE SURE HOOKS.JSON HAS CORRECT DIRECTORY BEFORE COPY\n\n\ntype 1 to copy hooks.json and move to proper directory \n\n type 2 to remove hooks.json to use so program no longer runs")
    if user == "1" || user == 1:
        copy_hook()
        print("hooks.json has been created")
    elif user == "2" || user == 2:
        remove_hook()
        print("hooks.json has been removed")
    else:
        continue 
