#!/usr/bin/env python3
"""Independent strict parse of owned synthetic raw APM UDIF fixture only."""
import pathlib,struct,plistlib,zlib,hashlib,sys

def verify(raw_path,image_path):
 raw=pathlib.Path(raw_path).read_bytes();image=pathlib.Path(image_path).read_bytes();assert 512<=len(raw)<=8380416 and len(raw)%512==0 and len(image)<=8388608
 t=image[-512:];assert struct.unpack_from('>IIIIQQQQQII',t)==(0x6b6f6c79,4,512,1,0,0,len(raw),0,0,1,1);assert image[:len(raw)]==raw
 offset,n=struct.unpack_from('>QQ',t,216);assert offset==len(raw) and offset+n+512==len(image)
 assert struct.unpack_from('>III',t,80)==(2,32,zlib.crc32(raw));assert struct.unpack_from('>IQ',t,488)==(1,len(raw)//512)
 resources=plistlib.loads(image[offset:offset+n])['resource-fork'];assert set(resources)=={'blkx','plst'};legacy=resources['plst'];assert len(legacy)==1 and len(legacy[0]['Data'])==1032 and struct.unpack_from('>HH',legacy[0]['Data'],516)==(1,1)
 pos=0;checks=[]
 for entry in resources['blkx']:
  b=entry['Data'];assert len(b)==284;magic,version,start,count,data_start,buffer,descriptor=struct.unpack_from('>IIQQQII',b);assert (magic,version,start,data_start,buffer)==(0x6d697368,1,pos,0,0) and count>0 and start+count<=len(raw)//512
  signed_desc=descriptor if descriptor<2**31 else descriptor-2**32;assert entry['ID']==str(signed_desc)
  region=raw[start*512:(start+count)*512];crc=zlib.crc32(region);checks.append(crc);assert struct.unpack_from('>III',b,64)==(2,32,crc);assert struct.unpack_from('>I',b,200)==(2,)
  assert struct.unpack_from('>IIQQQQ',b,204)==(1,0,0,count,start*512,len(region));assert struct.unpack_from('>IIQQQQ',b,244)==(0xffffffff,0,count,0,(start+count)*512,0);pos+=count
 assert pos==len(raw)//512;master=zlib.crc32(b''.join(struct.pack('>I',c) for c in checks));assert struct.unpack_from('>III',t,352)==(2,32,master)
 print('independent APM UDIF',len(raw),len(image),'regions',len(checks),'master',hex(master),'raw',hashlib.sha256(raw).hexdigest(),'image',hashlib.sha256(image).hexdigest())
if __name__=='__main__':verify(*sys.argv[1:])
