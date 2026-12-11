import sys
def parse(path):
    mem={}; base=0; start=[]
    for ln in open(path):
        ln=ln.strip()
        if not ln: continue
        b=bytes.fromhex(ln[1:]); assert sum(b)&0xff==0, ln
        n,addr,t=b[0],(b[1]<<8)|b[2],b[3]; d=b[4:4+n]
        if t==0:
            for i,x in enumerate(d): mem[base+addr+i]=x
        elif t==4: base=int.from_bytes(d,'big')<<16
        elif t==2: base=int.from_bytes(d,'big')<<4
    return mem
def rec(t,addr,data):
    b=bytes([len(data),addr>>8&0xff,addr&0xff,t])+data
    return ':'+(b+bytes([(-sum(b))&0xff])).hex().upper()
def patch_hex(src,dst,patches):
    out=[]; base=0; done=set()
    for ln in open(src):
        s=ln.strip()
        if not s: continue
        b=bytearray(bytes.fromhex(s[1:])); n,addr,t=b[0],(b[1]<<8)|b[2],b[3]
        if t==4: base=int.from_bytes(b[4:6],'big')<<16
        if t==0:
            for a,(old,new) in patches.items():
                o=a-(base+addr)
                if 0<=o<n:
                    assert b[4+o]==old, (hex(a),b[4+o]); b[4+o]=new; done.add(a)
            s=rec(0,addr,bytes(b[4:4+n]))
        out.append(s)
    assert done==set(patches), 'missing patches'
    open(dst,'w',newline='\r\n').write('\n'.join(out)+'\n')
if __name__=='__main__':
    src,binf=sys.argv[1],sys.argv[2]
    m=parse(src); B=open(binf,'rb').read()
    lo=min(m); print('hex start',hex(lo),'len',max(m)-lo+1,'bin len',len(B))
    print('hex==bin:', all(m.get(0x08010000+i)==B[i] for i in range(len(B))))
