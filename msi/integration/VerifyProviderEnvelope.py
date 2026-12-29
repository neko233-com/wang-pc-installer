#!/usr/bin/env python3
"""Independent exact synthetic WMSI0001 wire decoder; never invokes MSI APIs."""
import hashlib, pathlib, struct, sys
lines=pathlib.Path(sys.argv[1]).read_text().splitlines(); assert len(lines)==2
wire=bytes.fromhex(lines[0]); assert hashlib.sha256(wire).hexdigest()==lines[1]
magic,size,count,reserved=struct.unpack_from('<8sIHH',wire)
assert (magic,size,count,reserved)==(b'WMSI0001',len(wire),3,0)
at=16
def field():
    global at
    n=struct.unpack_from('<H',wire,at)[0]; at+=2
    out=wire[at:at+n]; assert len(out)==n and n>0; at+=n; return out.decode('ascii')
assert [field() for _ in range(9)]==['{11111111-1111-4111-8111-111111111111}','{22222222-2222-4222-8222-222222222222}','{33333333-3333-4333-8333-333333333333}','{44444444-4444-4444-8444-444444444444}','1.0.0','Synthetic App','Test Vendor','MYAPP','App.exe']
actual=[]
for _ in range(count):
    name,code=field(),field(); length=struct.unpack_from('<I',wire,at)[0];at+=4;actual.append((name,code,length))
assert actual==[('App.exe','{55555555-5555-4555-8555-555555555555}',3),('Empty.txt','{66666666-6666-4666-8666-666666666666}',0),('Data.bin','{77777777-7777-4777-8777-777777777777}',5)]
cab_len=struct.unpack_from('<I',wire,at)[0];at+=4;cab=wire[at:at+cab_len]
assert at+cab_len==len(wire) and cab_len==117 and hashlib.sha256(cab).hexdigest()=='ba64cfb76cb7b7798fc39f650a0f7a560a90f727deef0612adb6d4c7a4d52ad0'
print('WMSI0001 exact typed fields and CAB SHA PASS',len(wire),lines[1])
