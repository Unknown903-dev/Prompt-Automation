import ctypes
import ctypes.util
import time

# macOS CoreGraphics API
cg = ctypes.cdll.LoadLibrary(ctypes.util.find_library("ApplicationServices"))

class CGPoint(ctypes.Structure):
    _fields_ = [("x", ctypes.c_double), ("y", ctypes.c_double)]

cg.CGWarpMouseCursorPosition.argtypes = [CGPoint]
cg.CGWarpMouseCursorPosition.restype = ctypes.c_int32

cg.CGEventCreateKeyboardEvent.argtypes = [ctypes.c_void_p, ctypes.c_uint16, ctypes.c_bool]
cg.CGEventCreateKeyboardEvent.restype = ctypes.c_void_p

cg.CGEventPost.argtypes = [ctypes.c_uint32, ctypes.c_void_p]
cg.CGEventPost.restype = None

cg.CFRelease.argtypes = [ctypes.c_void_p]
cg.CFRelease.restype = None

# Event tap: send events to the HID system
kCGHIDEventTap = 0

# Mac virtual key codes (kVK_* in Carbon's Events.h)
ENTER = 0x24
Up_arrow = 0x7E
Down_arrow = 0x7D

# Move cursor
def move_cursor(x, y):
    cg.CGWarpMouseCursorPosition(CGPoint(x, y))

# Press and release a key
def press_key(key_code):
    for key_down in (True, False):
        event = cg.CGEventCreateKeyboardEvent(None, key_code, key_down)
        cg.CGEventPost(kCGHIDEventTap, event)
        cg.CFRelease(event)

# Example usage
if __name__ == "__main__":
    move_cursor(500, 500)
    #press_key(Down_arrow)
    #press_key(ENTER)

# this command opens the application when ran on terminal
#open -a "Visual Studio Code"
#open -a "Chat gpt"
