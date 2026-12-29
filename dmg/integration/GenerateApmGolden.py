#!/usr/bin/env python3
"""Independent tiny synthetic APM structure and raw UDIF region golden."""
import pathlib,sys,struct,zlib,hashlib,base64
root=pathlib.Path(__file__).resolve().parent.parent
raw=bytearray(6*512);struct.pack_into('>HHI',raw,0,0x4552,512,6)
for i,start,count,typ in [(1,1,2,'Apple_partition_map'),(2,3,2,'Apple_HFS')]:
 p=i*512;struct.pack_into('>HHIII',raw,p,0x504d,0,2,start,count);raw[p+48:p+48+len(typ)]=typ.encode()
raw[3*512:3*512+3]=b'abc';raw=bytes(raw);sha=lambda x:hashlib.sha256(x).hexdigest();resources='';values=[]
for start,count,desc,name in [(0,1,-1,'Driver Descriptor Map (DDM : 0)'),(1,2,0,'Apple (Apple_partition_map : 1)'),(3,2,1,'WangVolume (Apple_HFS : 2)'),(5,1,2,'Unused (Apple_Free : 3)')]:
 offset=start*512;size=count*512;crc=zlib.crc32(raw[offset:offset+size]);values.append(crc);m=bytearray(284);struct.pack_into('>IIQQQII',m,0,0x6d697368,1,start,count,0,0,desc&0xffffffff);struct.pack_into('>III',m,64,2,32,crc);struct.pack_into('>I',m,200,2);struct.pack_into('>IIQQQQ',m,204,1,0,0,count,offset,size);struct.pack_into('>IIQQQQ',m,244,0xffffffff,0,count,0,offset+size,0)
 resources+='<dict><key>Attributes</key><string>0x0050</string><key>CFName</key><string>'+name+'</string><key>Data</key><data>'+base64.b64encode(m).decode()+'</data><key>ID</key><string>'+str(desc)+'</string><key>Name</key><string>'+name+'</string></dict>'
legacy=bytearray(1032);struct.pack_into('>HH',legacy,516,1,1)
xml=('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0"><dict><key>resource-fork</key><dict><key>blkx</key><array>'+resources+'</array><key>plst</key><array><dict><key>Attributes</key><string>0x0050</string><key>Data</key><data>'+base64.b64encode(legacy).decode()+'</data><key>ID</key><string>0</string><key>Name</key><string></string></dict></array></dict></dict></plist>\n').encode();data_crc=zlib.crc32(raw);master=zlib.crc32(b''.join(struct.pack('>I',x) for x in values));trailer=bytearray(512);struct.pack_into('>IIIIQQQQQII',trailer,0,0x6b6f6c79,4,512,1,0,0,len(raw),0,0,1,1)
id=bytearray(hashlib.sha256(('wang-udif-segment/1\napm-device\n'+sha(raw)).encode()).digest()[:16]);id[6]=id[6]%16+64;id[8]=id[8]%64+128;trailer[64:80]=id
struct.pack_into('>III',trailer,80,2,32,data_crc);struct.pack_into('>QQ',trailer,216,len(raw),len(xml));struct.pack_into('>III',trailer,352,2,32,master);struct.pack_into('>IQ',trailer,488,1,6);image=raw+xml+trailer
s=f'''// Independent tiny six-sector APM structural fixture (not a filesystem).
import "../src/Lib.wang" as dmg;
import binary;
fn raw()->bytes{{const b=Bytes.New(3072);binary.write_be(b,0,2,17746);binary.write_be(b,2,2,512);binary.write_be(b,4,4,6);for i in 1..3{{const p=i*512;binary.write_be(b,p,2,20557);binary.write_be(b,p+4,4,2);binary.write_be(b,p+8,4,1+(i-1)*2);binary.write_be(b,p+12,4,2);var typ="Apple_partition_map";if(i==2){{typ="Apple_HFS";}}const t=typ.AsBytes();Assert(binary.copy(b,p+48,t,0,t.Len()));}}b[1536]=97;b[1537]=98;b[1538]=99;return b;}}
@Test
fn ExactApmRegionMap(){{
 const input=raw();Assert(!dmg.BuildRawUdif(input,"device").Info.Ok);const result=dmg.BuildRawUdif(input,"apm-device");Assert(result.Info.Ok&&result.Info.Sectors==6&&result.Info.RawBytes==3072);AssertEq(result.Info.RawSha256,"{sha(raw)}");AssertEq(result.Info.ImageSha256,"{sha(image)}");AssertEq(result.Info.MasterCrc32,{master} as int64);const extracted=dmg.ExtractRawUdif(result.Data);Assert(extracted.Info.Ok&&extracted.Info.Variant=="apm-device");AssertEq(Crypto.HexEncode(extracted.Data),Crypto.HexEncode(input));
}}
@Test
fn InvalidApmMapFailClosed(){{
 const a=raw();binary.write_be(a,1024+8,4,2);Assert(!dmg.BuildRawUdif(a,"apm-device").Info.Ok);
 const b=raw();binary.write_be(b,512+4,4,33);Assert(!dmg.BuildRawUdif(b,"apm-device").Info.Ok);
 const c=raw();c[1024+48]=88;Assert(!dmg.BuildRawUdif(c,"apm-device").Info.Ok);
}}
'''
p=root/'tests/ApmUdif.test.wang'
if '--check' in sys.argv:assert p.read_text()==s
else:p.write_text(s)
print('apm',sha(raw),sha(image),len(image))
