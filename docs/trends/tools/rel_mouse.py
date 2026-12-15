"""Send small RELATIVE mouse movements (like a physical mouse) so Roblox's locked camera turns smoothly.
Usage: python rel_mouse.py DX DY [STEPS] [CLICK]
  DX, DY : total pixels to move; split into STEPS small moves (default 10)
  CLICK  : optional 'click' to left-click after moving
Only OS input (SendInput); does not read or modify any game.
"""
import ctypes, sys, time
from ctypes import wintypes

MOUSEEVENTF_MOVE, MOUSEEVENTF_LEFTDOWN, MOUSEEVENTF_LEFTUP = 0x1, 0x2, 0x4
ULONG_PTR = ctypes.c_size_t

class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", wintypes.LONG), ("dy", wintypes.LONG), ("mouseData", wintypes.DWORD),
                ("dwFlags", wintypes.DWORD), ("time", wintypes.DWORD), ("dwExtraInfo", ULONG_PTR)]

class INPUT(ctypes.Structure):
    class _U(ctypes.Union):
        _fields_ = [("mi", MOUSEINPUT), ("pad", ctypes.c_byte * 32)]
    _anonymous_ = ("u",)
    _fields_ = [("type", wintypes.DWORD), ("u", _U)]

def send(flags, dx=0, dy=0):
    inp = INPUT(type=0)
    inp.mi = MOUSEINPUT(dx, dy, 0, flags, 0, 0)
    ctypes.windll.user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))

dx, dy = int(sys.argv[1]), int(sys.argv[2])
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 10
for i in range(steps):
    send(MOUSEEVENTF_MOVE, round(dx * (i + 1) / steps) - round(dx * i / steps),
         round(dy * (i + 1) / steps) - round(dy * i / steps))
    time.sleep(0.01)
if len(sys.argv) > 4 and sys.argv[4] == "click":
    time.sleep(0.05); send(MOUSEEVENTF_LEFTDOWN); time.sleep(0.06); send(MOUSEEVENTF_LEFTUP)
print("ok")
