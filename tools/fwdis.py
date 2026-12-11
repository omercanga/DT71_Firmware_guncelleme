import sys, struct, capstone
B=open(sys.argv[1],'rb').read(); BASE=0x08010000
md=capstone.Cs(capstone.CS_ARCH_ARM, capstone.CS_MODE_THUMB|capstone.CS_MODE_MCLASS); md.detail=False; md.skipdata=True
def dis(start,end):
    off=start-BASE
    for i in md.disasm(B[off:end-BASE], start):
        print(f"{i.address:08x}: {i.mnemonic:8s} {i.op_str}")
def refs(val):
    v=struct.pack('<I',val); r=[]; i=0
    while True:
        i=B.find(v,i)
        if i<0: break
        r.append(BASE+i); i+=1
    return r
if sys.argv[2]=='dis': dis(int(sys.argv[3],16),int(sys.argv[4],16))
elif sys.argv[2]=='refs':
    for a in sys.argv[3:]: print(a, [hex(x) for x in refs(int(a,16))])
