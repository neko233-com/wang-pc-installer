#!/usr/bin/env python3
"""Independent MS-CAB 1.3 parser + system libarchive extraction for synthetic fixture."""
import hashlib, pathlib, shutil, struct, subprocess, sys, tempfile

def parse_cabinet(wire, expected):
    header = struct.unpack_from('<4s5IBB5H', wire)
    assert header == (b'MSCF', 0, len(wire), 0, 44, 0, 3, 1, 1, len(expected), 0, 1, 0)
    data_at, blocks, compression = struct.unpack_from('<IHH', wire, 36)
    assert compression == 0 and blocks == (sum(map(len, expected.values())) + 32767)//32768
    records=[]; at=44
    for key, payload in expected.items():
        length, offset, folder, date, time, attr=struct.unpack_from('<IIHHHH',wire,at)
        end=wire.index(0,at+16,data_at); filename=wire[at+16:end].decode('ascii')
        assert (filename,length,folder,date,time,attr)==(key,len(payload),0,33,0,32)
        assert offset == sum(n for _, _, n in records)
        records.append((filename,offset,length));at=end+1
    assert at==data_at
    chunks=[];at=data_at
    for i in range(blocks):
        checksum, length, raw=struct.unpack_from('<IHH',wire,at)
        assert checksum==0 and 0<length<=32768 and raw==length
        if i+1<blocks:assert length==32768
        assert len(wire[at+8:at+8+length])==length
        chunks.append(wire[at+8:at+8+length]);at+=8+length
    assert at==len(wire)
    data=b''.join(chunks);assert data==b''.join(expected.values())
    assert {name:data[start:start+n] for name,start,n in records}==expected
    return blocks

lines=pathlib.Path(sys.argv[1]).read_text().splitlines(); assert len(lines)==4
# Small fixture exact bytes independently specified from the MS-CAB layout.
# File table F1 (3 B), F2 (0 B), F3 (5 B), one 8-byte CFDATA block.
golden=bytes.fromhex('4d5343460000000075000000000000002c000000000000000301010003000000010000006500000001000000030000000000000000002100000020004631000000000003000000000021000000200046320005000000030000000000210000002000463300000000000800080000010200ff800d0a')
for i,size in enumerate((3,32767)):
    wire=bytes.fromhex(lines[2*i]);digest=hashlib.sha256(wire).hexdigest();assert digest==lines[2*i+1]
    expected={'F1':bytes(x%251 for x in range(size)),'F2':b'','F3':bytes.fromhex('00ff800d0a')}
    blocks=parse_cabinet(wire,expected);assert blocks==i+1
    if i==0:assert wire==golden
    if shutil.which('bsdtar'):
        with tempfile.TemporaryDirectory(prefix='wang-cab-check-') as scratch:
            root=pathlib.Path(scratch);cab=root/'fixture.cab';cab.write_bytes(wire);dest=root/'extract';dest.mkdir()
            subprocess.run(['bsdtar','-xf',str(cab),'-C',str(dest)],check=True,timeout=10)
            assert {p.name:p.read_bytes() for p in dest.iterdir()}==expected
    else: raise SystemExit('bsdtar independent extraction unavailable')
    print('MS-CAB parse + libarchive extraction PASS',len(wire),blocks,digest)
