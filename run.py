import ctypes
import ctypes.util
import time
from keyboard_movement import *
from commands import *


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
time.sleep(1)
Click(337.46484375, 487.8984375)
paste()





#Click(1394.18359375, 580.57421875)


x, y = get_mouse_location()
print(f"Mouse is at ({x}, {y})")