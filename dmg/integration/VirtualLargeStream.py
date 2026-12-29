#!/usr/bin/env python3
"""Maintainer-only independent virtual stream golden; NEVER emits or mounts image."""
import argparse,hashlib,os,subprocess,struct,zlib,plistlib
from pathlib import Path
parser=argparse.ArgumentParser()
for key in ("probe","home","app","font","license"):
 parser.add_argument("--"+key,required=True,type=Path)
args=parser.parse_args()
binary=args.probe.absolute();assert binary.is_file() and not binary.is_symlink()
assert args.home.is_dir() and not args.home.is_symlink()
# Only the exact known benign probe, never arbitrary executable input.
assert hashlib.file_digest(binary.open("rb"),"sha256").hexdigest()=="293f83f2f8e21667320c15a6b68ad9e999c6a09fca851590e8ff40f46ae2cfe9"
env={'CWANG':'0','PATH':'','HOME':str(args.home.absolute())}
def run(args):return subprocess.run([str(binary),*args],env=env,check=True,capture_output=True,timeout=10).stdout.decode().splitlines()
lines=run([]);header,*rest=lines
raw_size,image_size,used,alt=map(int,header.split()[1:])
assert (raw_size,image_size,used)==(16809984,16814167,10981376)
prefix=bytes.fromhex(rest[0].split()[1]);alternate=bytes.fromhex(rest[1].split()[1]);info=bytes.fromhex(rest[2].split()[1]);assert len(prefix)==110592 and len(alternate)==512
assert hashlib.sha256(prefix).hexdigest()=='1a01ef21ef466451495f77601e7f0aa3134b25e1b965e381117acff92cb3265b'
files={ 'Fixture.app/Contents/Info.plist':info,'Fixture.app/Contents/MacOS/fixture':args.app,'Fixture.app/Contents/Resources/fonts/NotoSansSC-Regular.ttf':args.font,'Fixture.app/Contents/Resources/fonts/OFL-NotoSansSC.txt':args.license}
at=0;raw_crc=0;h=hashlib.sha256();zero=bytes(262144);region=[0,0,0];bounds=[0,512,32768,raw_size]
def emit(b):
 global at,raw_crc,volume_crc
 assert len(b)<=262144 and at+len(b)<=raw_size
 h.update(b);raw_crc=zlib.crc32(b,raw_crc)
 for i in range(3):
  lo=max(at,bounds[i]);hi=min(at+len(b),bounds[i+1])
  if lo<hi:region[i]=zlib.crc32(b[lo-at:hi-at],region[i])
 at+=len(b)
def pad(target):
 assert at<=target
 while at<target:emit(zero[:min(target-at,len(zero))])
emit(prefix)
seen=set()
for line in rest[3:]:
 word,key,off,size,alloc,digest=line.split();assert word=='FILE' and key in files and key not in seen;seen.add(key);off,size,alloc=map(int,(off,size,alloc));assert size>0 and alloc>=size;pad(off)
 source=files[key];local=hashlib.sha256()
 if isinstance(source,bytes):assert len(source)==size;emit(source);local.update(source)
 else:
  fd=os.open(source,os.O_RDONLY|os.O_NOFOLLOW);st=os.fstat(fd);assert st.st_size==size;got=0
  try:
   while got<size:
    b=os.read(fd,min(262144,size-got));assert b;got+=len(b);emit(b);local.update(b)
   end=os.fstat(fd);assert (st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns)==(end.st_dev,end.st_ino,end.st_size,end.st_mtime_ns)
  finally:os.close(fd)
 assert local.hexdigest()==digest;pad(off+alloc)
assert seen==set(files) and at==used
pad(alt);emit(alternate);pad(raw_size);assert at==raw_size
raw_sha=h.hexdigest();volume_crc=region[2]
assert raw_sha=='933640c0e68986f2e99f72e114dd5519931260d31b3d5781895d9af7dc47d85c' and raw_crc==0x3db5fc58 and region==[0x7101098c,0x66ac5588,0x6bf8130a]
tail_line,=run([raw_sha,str(raw_crc),str(volume_crc)]);tail=bytes.fromhex(tail_line.split()[1]);assert len(tail)==4183 and len(tail)+raw_size==image_size
koly=tail[-512:];assert struct.unpack_from('>IIIIQQQQQII',koly)==(0x6b6f6c79,4,512,1,0,0,raw_size,0,0,1,1)
offset,n=struct.unpack_from('>QQ',koly,216);assert offset==raw_size and n==len(tail)-512
assert struct.unpack_from('>III',koly,80)==(2,32,raw_crc);assert struct.unpack_from('>IQ',koly,488)==(1,raw_size//512)
resources=plistlib.loads(tail[:-512])['resource-fork'];assert set(resources)=={'blkx','plst'}
pos=0
for i,entry in enumerate(resources['blkx']):
 b=entry['Data'];assert len(b)==284;magic,version,start,count,data_start,buffer,descriptor=struct.unpack_from('>IIQQQII',b)
 assert (magic,version,start,data_start,buffer)==(0x6d697368,1,pos,0,0) and start*512==bounds[i] and (start+count)*512==bounds[i+1]
 assert struct.unpack_from('>III',b,64)==(2,32,region[i]);assert struct.unpack_from('>IIQQQQ',b,204)==(1,0,0,count,start*512,count*512);pos+=count
master=zlib.crc32(b''.join(struct.pack('>I',c) for c in region));assert struct.unpack_from('>III',koly,352)==(2,32,master)
h.update(tail)
assert h.hexdigest()=='4f56826a54f69e9a2d5fbc09e804390bab0f70602fff1768d79e4612d68a3466' and hashlib.sha256(tail).hexdigest()=='d5165bc401a6892b5533da4b211c99502844bad74d931ba166042fe521729fb1'
print('virtual exact raw SHA',raw_sha,'raw CRC',hex(raw_crc),'region CRC',*[hex(x) for x in region],'master',hex(master))
print('virtual exact image SHA',h.hexdigest(),'bytes',image_size,'tail SHA',hashlib.sha256(tail).hexdigest())
print('all four payload bytes/hash verified; no output image or app execution')
