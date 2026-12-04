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

cg.CGEventCreateMouseEvent.argtypes = [ctypes.c_void_p, ctypes.c_uint32, CGPoint, ctypes.c_uint32]
cg.CGEventCreateMouseEvent.restype = ctypes.c_void_p

cg.CGEventPost.argtypes = [ctypes.c_uint32, ctypes.c_void_p]
cg.CGEventPost.restype = None

cg.CFRelease.argtypes = [ctypes.c_void_p]
cg.CFRelease.restype = None

cg.CGEventSetFlags.argtypes = [ctypes.c_void_p, ctypes.c_uint64]
cg.CGEventSetFlags.restype = None

cg.CGEventSetIntegerValueField.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_int64]
cg.CGEventSetIntegerValueField.restype = None

# Event tap: send events to the HID system
kCGHIDEventTap = 0

# Mouse event types (CGEventTypes.h)
kCGEventLeftMouseDown = 1
kCGEventLeftMouseUp = 2
kCGMouseButtonLeft = 0

kCGEventMouseMoved = 5
kCGMouseEventClickState = 1

kCGEventFlagMaskCommand = 0x00100000


# Mac virtual key codes (kVK_* in Carbon's Events.h)
ENTER = 0x24
UP = 0x7E
DOWN = 0x7D

Letter_C = 0x08
Letter_V = 0x09
Command = 0x37

# Move cursor
def move_cursor(x, y):
    cg.CGWarpMouseCursorPosition(CGPoint(x, y))

# Press and release a key
def press_key(key_code):
    for key_down in (True, False):
        event = cg.CGEventCreateKeyboardEvent(None, key_code, key_down)
        cg.CGEventPost(kCGHIDEventTap, event)
        cg.CFRelease(event)

# Click at (x, y): move the cursor, then send left-button down and up
def Click(x, y, clicks=1):
    point = CGPoint(x, y)
    move = cg.CGEventCreateMouseEvent(None, kCGEventMouseMoved, point, kCGMouseButtonLeft)
    cg.CGEventPost(kCGHIDEventTap, move)
    cg.CFRelease(move)
    time.sleep(0.05)
    for n in range(1, clicks + 1):
        for event_type in (kCGEventLeftMouseDown, kCGEventLeftMouseUp):
            event = cg.CGEventCreateMouseEvent(None, event_type, point, kCGMouseButtonLeft)
            cg.CGEventSetIntegerValueField(event, kCGMouseEventClickState, n)
            cg.CGEventPost(kCGHIDEventTap, event)
            cg.CFRelease(event)
        time.sleep(0.05)

# Press a key while holding Command (for example, Cmd+C or Cmd+V)
def press_command_key(key_code):
    for key_down in (True, False):
        event = cg.CGEventCreateKeyboardEvent(None, key_code, key_down)
        cg.CGEventSetFlags(event, kCGEventFlagMaskCommand if key_down else 0)
        cg.CGEventPost(kCGHIDEventTap, event)
        cg.CFRelease(event)

def copy():
    press_command_key(Letter_C)

def paste():
    press_command_key(Letter_V)



cg.CGEventCreate.argtypes = [ctypes.c_void_p]
cg.CGEventCreate.restype = ctypes.c_void_p

cg.CGEventGetLocation.argtypes = [ctypes.c_void_p]
cg.CGEventGetLocation.restype = CGPoint

# Return the current mouse position as (x, y) in screen points
def get_mouse_location():
    event = cg.CGEventCreate(None)
    point = cg.CGEventGetLocation(event)
    cg.CFRelease(event)
    return point.x, point.y
    