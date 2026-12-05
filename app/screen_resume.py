"""Experimental v1.1 resume for the locally verified normal-mode COM4 panel.

No flash writes. USB detach does not distinguish sleep from unplugging;
reconnecting either restores a previously active session. No serial ACK/page
readback exists: successful WriteFile is not proof of the visible page.
"""
import ctypes as C
from ctypes import wintypes as W
import time

PAGE_29 = bytes.fromhex('5aa507107000001d3f0a')

def screen_present():
    from serial.tools import list_ports
    return [p.device for p in list_ports.comports()
            if (p.vid,p.pid)==(0xeeef,0x268a)] == ['COM4']

def restore_page():
    # This prototype deliberately refuses other ports, including boot COM6.
    if not screen_present():
        raise RuntimeError('일반 USB 화면 장치 COM4를 찾지 못했습니다.')
    k=C.WinDLL('kernel32',use_last_error=True)
    k.CreateFileW.argtypes=[W.LPCWSTR,W.DWORD,W.DWORD,C.c_void_p,W.DWORD,W.DWORD,W.HANDLE]
    k.CreateFileW.restype=W.HANDLE
    k.CloseHandle.argtypes=[W.HANDLE]
    class Timeouts(C.Structure):
        _fields_=[(name,W.DWORD) for name in ('interval','rm','rc','wm','wc')]
    for name in ('GetCommTimeouts','SetCommTimeouts'):
        getattr(k,name).argtypes=[W.HANDLE,C.POINTER(Timeouts)]
    k.WriteFile.argtypes=[W.HANDLE,C.c_void_p,W.DWORD,C.POINTER(W.DWORD),C.c_void_p]
    handle=k.CreateFileW(r'\\.\COM4',0xc0000000,0,None,3,0,None)
    if handle==C.c_void_p(-1).value:raise C.WinError(C.get_last_error())
    saved=Timeouts();have_saved=False
    try:
        if not k.GetCommTimeouts(handle,C.byref(saved)):raise C.WinError(C.get_last_error())
        have_saved=True
        current=Timeouts(saved.interval,saved.rm,saved.rc,0,500)
        if not k.SetCommTimeouts(handle,C.byref(current)):raise C.WinError(C.get_last_error())
        count=W.DWORD();buf=C.create_string_buffer(PAGE_29)
        if not k.WriteFile(handle,buf,len(PAGE_29),C.byref(count),None) or count.value!=len(PAGE_29):
            raise RuntimeError('화면 복귀 명령 전송 실패. 자동 재시도하지 않습니다.')
    finally:
        if have_saved:k.SetCommTimeouts(handle,C.byref(saved))
        k.CloseHandle(handle)

class ResumeState:
    """Pure transition logic; at most one restore attempt per detach cycle."""
    def __init__(self):
        self.pending=False
        self.ready_since=None
        self.attempted=False
        self.watch_usb=False

    def cancel(self):
        self.pending=False;self.ready_since=None;self.attempted=False
        self.watch_usb=False

    def enter(self,present):
        self.cancel()
        # A wireless session has no screen CDC device. Its absence is not
        # a sleep event. Only arm USB sleep observation for a wired entry.
        self.watch_usb=bool(present)

    def observe(self,present,active,now):
        if not self.watch_usb:return None
        if not present:
            if active:self.pending=True
            self.ready_since=None;self.attempted=False
            return 'suspend' if active else None
        if not self.pending or self.attempted:return None
        if self.ready_since is None:self.ready_since=now
        if now-self.ready_since<2:return None
        self.attempted=True
        return 'restore'

    def restored(self):
        self.cancel()
        self.watch_usb=True
