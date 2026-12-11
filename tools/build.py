import struct,sys
import os; D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D); import hexpatch as h
P=sys.argv[1]; O=sys.argv[2]
elf=open(os.path.join(D,'stub.o'),'rb').read()
shoff=struct.unpack_from('<I',elf,0x20)[0]; shentsize,shnum,shstrndx=struct.unpack_from('<HHH',elf,0x2e)
secs=[struct.unpack_from('<IIIIIIIIII',elf,shoff+i*shentsize) for i in range(shnum)]
strtab=secs[shstrndx]; name=lambda o: elf[strtab[4]+o:elf.index(b'\0',strtab[4]+o)].decode()
text=[s for s in secs if name(s[0])=='.text'][0]; stub=elf[text[4]:text[4]+text[5]]
assert not any(name(s[0]).startswith('.rel') for s in secs), 'relocations present'
BASE=0x08010000; SB=0x0801DA98
symtab=[x for x in secs if x[1]==2][0]; symstr=secs[symtab[6]]
def sym(nm):
    for i in range(0,symtab[5],16):
        st_name,st_value=struct.unpack_from('<II',elf,symtab[4]+i)
        if elf[symstr[4]+st_name:elf.index(b'\0',symstr[4]+st_name)].decode()==nm: return st_value&~1
    raise KeyError(nm)
B=bytearray(open(f'{P}/DT71APP115/DT71APP115.bin','rb').read()); n0=len(B)
def bl(src,dst):
    off=dst-(src+4); s=(off>>24)&1; i1=(off>>23)&1; i2=(off>>22)&1
    j1=(~(i1^s))&1; j2=(~(i2^s))&1; imm10=(off>>12)&0x3ff; imm11=(off>>1)&0x7ff
    return struct.pack('<HH',0xF000|(s<<10)|imm10,0xD000|(j1<<13)|(j2<<11)|imm11)
VERSION=b'DT71 1.15u1\0'   # açılış ekranı (büyük font, x=8, en fazla 11 karakter)
patches={0xD198:(b'DT71 V1.15\0\0',VERSION), 0x5394:(b'\x01',b'\x00'), 0x56F6:(bytes.fromhex('032f0ad0'),bl(0x080156F6,SB+sym('hook_measure'))), 0x54EC:(bytes.fromhex('4ff47a70'),bl(0x080154EC,SB+sym('hook_mode')))}
for o,(old,new) in patches.items():
    assert B[o:o+len(old)]==old,(hex(o),B[o:o+4].hex()); B[o:o+len(new)]=new
B+=b"\xff"*(SB-BASE-len(B)); B+=stub
assert BASE+len(B)<=0x0801DB20, f"imaj DFU sınırını aşıyor: {BASE+len(B):#x}"
open(f'{O}/DT71APP115K.bin','wb').write(B)
# write hex: 32-byte records (DFU rejects HEX files larger than ~157 KB) with ext linear address records
lines=[]; addr=BASE; hi=None
for i in range(0,len(B),32):
    a=BASE+i
    if a>>16!=hi: hi=a>>16; lines.append(h.rec(4,0,struct.pack('>H',hi)))
    lines.append(h.rec(0,a&0xffff,bytes(B[i:i+32])))
lines.append(h.rec(5,0,struct.pack('>I',0x0801D6A9))); lines.append(':00000001FF')
open(f'{O}/DT71APP115K.hex','w',newline='\r\n').write('\n'.join(lines)+'\n')
m=h.parse(f'{O}/DT71APP115K.hex'); assert all(m[BASE+i]==B[i] for i in range(len(B)))
print('orig',n0,'new',len(B),'stub',len(stub))
