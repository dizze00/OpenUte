# =========
#  Imports
# =========


import sys
import time
import os
from teleprinter import keyboard as kb

# ==================
#  Alt Buffer Enter
# ==================


sys.stdout.write("\x1b[?1049h")
sys.stdout.flush()


# ==================
#  Helper Functions
# ==================


def write(message: str):
    sys.stdout.write(message)
    sys.stdout.flush()

def aal(array: list, toadd):
    x = array.reverse()
    x.append(toadd)
    return x.reverse()


# ============
#  Size Check
# ============


size = os.get_terminal_size()

rows = size.lines
columns = size.columns

if rows < 5: sys.exit("To little space to draw gui.")


# ===========
#  Variables
# ===========


tscreen = [""]
modeline = ""
cmdline = ""
vscreen = [
    msg
    for i, msg in enumerate(tscreen)
    if isinstance(msg, str) and i not in (0, rows - 1, rows - 2)
] + [
    modeline,
    "–",
    cmdline
]
old = []


mode = 0 # Mode 0 is just command line. Mode 1 is insert. Mode 2 is visual
cmdcap = False
running = True
cursor = "\033[10;5H"
cursorPos = [0,0]
curchar = ""

insertKeys = ("i", "o")

key = kb.Key()

def update(cursorPos:list,cursor:str,currentChar:str):

def getDirection(keyname: str):
    keyname = keyname.lower()
    str_direction = keyname[5:]
    direction = 0
    if str_direction == "up": direction = (0,1)
    elif str_direction == "down": direction = (0,-1)
    elif str_direction == "right": direction = (1,0)
    elif str_direction == "left": direction = (-1,0)
    else: direction = (0,0)
    return direction

def move(oldX: int, oldY: int, applificationCoordinates: tuple):
    global cursorPos
    newX = oldX + applificationCoordinates[0]
    newY = oldY + applificationCoordinates[1]



try:

    while running:
        waitKey = key.wait_for_key()
        pressed_Keys = key.get_key()
        
        if mode == 0:
            if waitKey in insertKeys:
                mode = 1
                cursor = "\033[10;5H"
            elif waitKey.lower().startswith("arrow"):
                mode = 2





finally:
    
    write("\x1b[?1049l")
