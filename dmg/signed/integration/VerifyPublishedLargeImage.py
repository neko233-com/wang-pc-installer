#!/usr/bin/env python3
"""Independent read-only known synthetic GUI DMG fixture verification.

No image output, mounting, app launch, installation or arbitrary XML source.
"""
import argparse,hashlib,os,plistlib,stat,struct,zlib
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument("--image",required=True,type=Path);a=p.parse_args()
fd=os.open(a.image,os.O_RDONLY|os.O_NOFOLLOW)
with os.fdopen(fd,"rb") as f:
 before=os.fstat(f.fileno());assert stat.S_ISREG(before.st_mode) and before.st_size==16814167
 h=hashlib.sha256();raw=16809984;regions=[]
 for length in (512,32256,16777216):
  crc=0;remaining=length
  while remaining:
   b=f.read(min(262144,remaining));assert b;h.update(b);crc=zlib.crc32(b,crc);remaining-=len(b)
  regions.append(crc)
 assert h.hexdigest()=="933640c0e68986f2e99f72e114dd5519931260d31b3d5781895d9af7dc47d85c"
 tail=f.read(4183);assert len(tail)==4183 and not f.read(1)
 h.update(tail);assert h.hexdigest()=="4f56826a54f69e9a2d5fbc09e804390bab0f70602fff1768d79e4612d68a3466"
 assert hashlib.sha256(tail).hexdigest()=="d5165bc401a6892b5533da4b211c99502844bad74d931ba166042fe521729fb1"
 assert regions==[0x7101098c,0x66ac5588,0x6bf8130a]
 koly=tail[-512:];assert struct.unpack_from(">IIIIQQQQQII",koly)==(0x6b6f6c79,4,512,1,0,0,raw,0,0,1,1)
 assert struct.unpack_from(">III",koly,80)==(2,32,0x3db5fc58)
 offset,n=struct.unpack_from(">QQ",koly,216);assert offset==raw and n==len(tail)-512
 rows=plistlib.loads(tail[:-512])["resource-fork"]["blkx"];assert len(rows)==3
 bounds=[0,512,32768,raw]
 for i,row in enumerate(rows):
  b=row["Data"];assert len(b)==284
  magic,version,start,count,data_start,buffer,descriptor=struct.unpack_from(">IIQQQII",b)
  assert (magic,version,data_start,buffer)==(0x6d697368,1,0,0)
  assert start*512==bounds[i] and (start+count)*512==bounds[i+1]
  assert struct.unpack_from(">III",b,64)==(2,32,regions[i])
  assert struct.unpack_from(">IIQQQQ",b,204)==(1,0,0,count,start*512,count*512)
 master=zlib.crc32(b"".join(struct.pack(">I",x) for x in regions))
 assert master==0xe4508472 and struct.unpack_from(">III",koly,352)==(2,32,master)
 after=os.fstat(f.fileno());assert (before.st_size,before.st_dev,before.st_ino,before.st_mtime_ns)==(after.st_size,after.st_dev,after.st_ino,after.st_mtime_ns)
print("actual known synthetic DMG SHA256/CRC/UDIF region map verified; no output or launch")
