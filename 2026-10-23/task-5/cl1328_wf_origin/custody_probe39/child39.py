"""Child only for five invented texts. No data paths or network."""
import ctypes as C
import sys
H=C.c_void_p
U=C.c_uint32
def main():
    if len(sys.argv)!=6 or not sys.flags.isolated or not sys.dont_write_bytecode:return 51
    k=C.WinDLL('kernel32',use_last_error=True)
    write=k.WriteFile
    write.argtypes=[H,H,U,C.POINTER(U),H]
    write.restype=C.c_int
    info=k.GetHandleInformation
    info.argtypes=[H,C.POINTER(U)]
    info.restype=C.c_int
    handles=[int(x) for x in sys.argv[1:]]
    if len(set(handles))!=5 or not all(x>0 for x in handles):return 52
    # The last two strings are hypothetical inner statuses including one negative control.
    body=(b'pebble blue\n',b'leaf green\n',b'paper kite\n',b'0\n',b'timeout\n')
    for h,x in zip(handles,body):
        bits=U()
        if not info(h,C.byref(bits)) or not bits.value&1:return 53
        data=C.create_string_buffer(x)
        sent=U()
        if not write(h,data,len(x),C.byref(sent),None) or sent.value!=len(x):return 54
    return 0
if __name__=='__main__':sys.exit(main())
