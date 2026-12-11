import sys,re,struct
B=open(sys.argv[1],'rb').read(); BASE=0x08010000
for line in open(sys.argv[2]):
    line=line.rstrip()
    m=re.match(r'([0-9a-f]{8}): (\S+)\s+(.*)',line)
    if m:
        a=int(m.group(1),16)
        mm=re.search(r'\[pc, #(-?0x[0-9a-f]+|\d+)\]',m.group(3))
        if mm and m.group(2).startswith('ldr'):
            lit=((a+4)&~3)+int(mm.group(1),0)
            o=lit-BASE
            if 0<=o<len(B)-3:
                v=struct.unpack('<I',B[o:o+4])[0]; line+=f"    ; [{lit:08x}]={v:#010x}"
                so=v-BASE
                if 0<=so<len(B):
                    s=B[so:so+16].split(b'\0')[0]
                    if len(s)>=3 and all(32<=c<127 for c in s): line+=f' "{s.decode()}"'
    print(line)
