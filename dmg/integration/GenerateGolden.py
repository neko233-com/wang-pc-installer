#!/usr/bin/env python3
"""Independent synthetic canonical UDIF vectors from public field layout."""
import pathlib,sys,struct,zlib,hashlib,base64
root=pathlib.Path(__file__).resolve().parent.parent
raw=bytes((i*17+3)%256 for i in range(1024));size=len(raw);sectors=size//512
sha=lambda x:hashlib.sha256(x).hexdigest()
crc=zlib.crc32(raw);master=zlib.crc32(struct.pack('>I',crc))
def emit(variant):
    m=bytearray(284);struct.pack_into('>IIQQQII',m,0,0x6d697368,1,0,sectors,0,sectors,0xfffffffe);struct.pack_into('>III',m,64,2,32,crc);struct.pack_into('>I',m,200,2)
    struct.pack_into('>IIQQQQ',m,204,1,0,0,sectors,0,size);struct.pack_into('>IIQQQQ',m,244,0xffffffff,0,sectors,0,size,0)
    b64=base64.b64encode(m).decode();xml=('<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict><key>resource-fork</key><dict><key>blkx</key><array><dict><key>Attributes</key><string>0x0050</string><key>CFName</key><string>whole disk (unknown partition : 0)</string><key>Data</key><data>'+b64+'</data><key>ID</key><string>0</string><key>Name</key><string>whole disk (unknown partition : 0)</string></dict></array></dict></dict></plist>\n').encode()
    trailer=bytearray(512);struct.pack_into('>IIIIQQQQQII',trailer,0,0x6b6f6c79,4,512,1,0,0,size,0,0,1,1)
    trailer[64:80]=hashlib.sha256(('wang-udif-segment/1\n'+variant+'\n'+sha(raw)).encode()).digest()[:16]
    struct.pack_into('>III',trailer,80,2,32,crc);struct.pack_into('>QQ',trailer,216,size,len(xml));struct.pack_into('>III',trailer,352,2,32,master);struct.pack_into('>IQ',trailer,488,1 if variant=='device' else 2,sectors)
    return raw+xml+trailer
one,two=emit('device'),emit('partition')
s=f'''// Independently generated exact UDIF layout goldens.
import "../src/Lib.wang" as dmg;
fn raw()->bytes{{const b=Bytes.New(1024);for i in 0..b.Len(){{b[i]=(i*17+3)%256;}}return b;}}
@Test
fn RawUdifExactGolden(){{
 const input=raw();const a=dmg.BuildRawUdif(input,"device");Assert(a.Info.Ok&&a.Info.RawBytes==1024&&a.Info.Sectors==2&&a.Data.Len()=={len(one)});
 AssertEq(a.Info.RawSha256,"{sha(raw)}");AssertEq(a.Info.ImageSha256,"{sha(one)}");AssertEq(a.Info.DataCrc32,{crc} as int64);AssertEq(a.Info.MasterCrc32,{master} as int64);
 const check=dmg.InspectRawUdif(a.Data);Assert(check.Ok&&check.ImageSha256==a.Info.ImageSha256);
 const extracted=dmg.ExtractRawUdif(a.Data);Assert(extracted.Info.Ok);AssertEq(Crypto.HexEncode(extracted.Data),Crypto.HexEncode(input));
 const b=dmg.BuildRawUdif(input,"partition");Assert(b.Info.Ok&&b.Info.Variant=="partition");AssertEq(b.Info.ImageSha256,"{sha(two)}");
}}
@Test
fn NoPartialOnCorruptOrUnsupportedImage(){{
 Assert(!dmg.BuildRawUdif(Bytes.New(0),"device").Info.Ok);Assert(!dmg.BuildRawUdif(Bytes.New(513),"device").Info.Ok);Assert(!dmg.BuildRawUdif(raw(),"other").Info.Ok);
 const a=dmg.BuildRawUdif(raw(),"device");a.Data[0]=99;const red=dmg.ExtractRawUdif(a.Data);Assert(!red.Info.Ok&&red.Data.Len()==0);
 const b=dmg.BuildRawUdif(raw(),"device");b.Data[b.Data.Len()-1]=1;Assert(!dmg.InspectRawUdif(b.Data).Ok);
 const c=dmg.BuildRawUdif(raw(),"device");c.Data[1024]=88;Assert(!dmg.InspectRawUdif(c.Data).Ok);
 const d=dmg.BuildRawUdif(raw(),"device");d.Data[d.Data.Len()-512+32]=255;Assert(!dmg.InspectRawUdif(d.Data).Ok);
 Assert(!dmg.InspectRawUdif(Bytes.New(1024)).Ok);
}}
'''
p=root/'tests/RawUdif.test.wang'
if '--check' in sys.argv:assert p.read_text()==s,'stale UDIF golden'
else:p.write_text(s)
print('raw',sha(raw),'device',sha(one),'partition',sha(two),'length',len(one))
