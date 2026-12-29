#!/usr/bin/env python3
"""Independent WMSI0002 strict decoder; never calls Windows Installer."""
import hashlib
import pathlib
import re
import struct
import sys

CAP = 4_250_000
PAYLOAD_CAP = 4_194_304
BLOCK = 32768
GUID = re.compile(r"\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\}")
SHORT = re.compile(r"[A-Za-z0-9_-]{1,8}(?:\.[A-Za-z0-9_-]{1,3})?")
ASCII = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 _-")

def require(valid):
    if not valid:
        raise ValueError("invalid WMSI0002")

def nondevice(value):
    stem = value.split(".")[0].upper()
    return stem not in {"CON", "PRN", "AUX", "NUL"} and not re.fullmatch(r"(?:COM|LPT)[1-9]", stem) and not stem.endswith(" ")

def short_name(value, folder=False):
    require(bool(SHORT.fullmatch(value)) and nondevice(value) and (not folder or "." not in value))

def long_name(value, language, dots, limit):
    require(1 <= len(value) <= limit and value[0] not in " ." and value[-1] not in " ." and ".." not in value and nondevice(value))
    require(all(c in ASCII or (dots and c == ".") or (language == 2052 and 0x4E00 <= ord(c) <= 0x9FA5) for c in value))
    # Independent exact roundtrip of the selected conservative repertoire.
    codec = "cp936" if language == 2052 else "cp1252"
    require(value.encode(codec).decode(codec) == value)

def guid(value, seen):
    require(bool(GUID.fullmatch(value)) and value != "{00000000-0000-0000-0000-000000000000}" and value not in seen)
    seen.add(value)

def version(value):
    pieces = value.split(".")
    require(len(pieces) == 3)
    for p, limit in zip(pieces, (255, 255, 65535)):
        require(bool(re.fullmatch(r"0|[1-9][0-9]{0,4}", p)) and int(p) <= limit)

def u16(b, at): return struct.unpack_from("<H", b, at)[0]
def u32(b, at): return struct.unpack_from("<I", b, at)[0]

def parse_cab(cab, rows):
    require(len(cab) >= 44 and cab[:4] == b"MSCF")
    require(u32(cab, 4) == u32(cab, 12) == u32(cab, 20) == 0)
    require(u32(cab, 8) == len(cab) and u32(cab, 16) == 44 and cab[24:26] == b"\x03\x01")
    require(u16(cab, 26) == 1 and u16(cab, 28) == len(rows) and u16(cab, 30) == 0 and u16(cab, 32) == 1 and u16(cab, 34) == 0)
    total = sum(r[3] for r in rows)
    require(1 <= total <= PAYLOAD_CAP)
    blocks = (total + BLOCK - 1) // BLOCK
    data_start = u32(cab, 36)
    require(44 <= data_start <= len(cab) and u16(cab, 40) == blocks and u16(cab, 42) == 0 and len(cab) - data_start == total + 8 * blocks)
    at, offset = 44, 0
    for i, row in enumerate(rows, 1):
        key = f"F{i}".encode("ascii") + b"\0"
        require(at + 16 + len(key) <= data_start)
        require(struct.unpack_from("<IIHHHH", cab, at) == (row[3], offset, 0, 33, 0, 32))
        require(cab[at+16:at+16+len(key)] == key)
        at += 16 + len(key)
        offset += row[3]
    require(at == data_start and offset == total)
    remaining = total
    for _ in range(blocks):
        n = min(BLOCK, remaining)
        require(at + 8 + n <= len(cab) and struct.unpack_from("<IHH", cab, at) == (0, n, n))
        remaining -= n
        at += 8 + n
    require(at == len(cab) and remaining == 0)

def parse(wire):
    require(24 <= len(wire) <= CAP)
    magic, size, count, flags, language, codepage, reserved = struct.unpack_from("<8sIHHHHI", wire)
    require(magic == b"WMSI0002" and size == len(wire) and 1 <= count <= 64 and flags <= 3 and reserved == 0)
    require((language, codepage) in ((1033, 1252), (2052, 936)))
    at = 24
    def field(limit):
        nonlocal at
        n = u16(wire, at)
        at += 2
        require(1 <= n <= limit and at + n <= len(wire))
        v = wire[at:at+n].decode("utf8", "strict")
        at += n
        return v
    meta = [field(n) for n in (38,38,38,13,192,192,8,192,384)]
    seen = set()
    for v in meta[:3]: guid(v, seen)
    version(meta[3])
    long_name(meta[4], language, False, 64)
    long_name(meta[5], language, False, 64)
    short_name(meta[6], True)
    long_name(meta[7], language, True, 64)
    long_name(meta[8], language, True, 128)
    shortcuts = []
    for bit in (1,2):
        if flags & bit:
            record = (field(38), field(8), field(192))
            guid(record[0], seen)
            short_name(record[1], True)
            long_name(record[2], language, False, 64)
            shortcuts.append(record)
    rows, names = [], set()
    total, entry = 0, 0
    for _ in range(count):
        s,l,g = field(12),field(384),field(38)
        n = u32(wire, at)
        at += 4
        short_name(s)
        long_name(l, language, True, 128)
        guid(g, seen)
        aliases = {s.upper(),l.upper()}
        require(not (aliases & names))
        names.update(aliases)
        require(n <= PAYLOAD_CAP - total)
        total += n
        if l == meta[8]:
            require(n > 0 and s.lower().endswith(".exe") and l.lower().endswith(".exe"))
            entry += 1
        rows.append((s,l,g,n))
    require(entry == 1 and 1 <= total <= PAYLOAD_CAP)
    n = u32(wire, at)
    at += 4
    require(at+n == len(wire))
    cab = wire[at:]
    parse_cab(cab, rows)
    return (language,codepage,flags,meta,shortcuts,rows,cab)

def repack(parsed):
    language, codepage, flags, meta, shortcuts, rows, cab = parsed
    def field(s):
        b = s.encode("utf8")
        return struct.pack("<H",len(b)) + b
    body = b"".join(map(field,meta)) + b"".join(field(v) for record in shortcuts for v in record)
    body += b"".join(field(s)+field(l)+field(g)+struct.pack("<I",n) for s,l,g,n in rows)
    body += struct.pack("<I",len(cab)) + cab
    return struct.pack("<8sIHHHHI",b"WMSI0002",24+len(body),len(rows),flags,language,codepage,0)+body

def reject(wire):
    try:
        parse(wire)
    except (ValueError, struct.error, UnicodeError):
        return
    raise AssertionError("forged WMSI0002 accepted")

def main():
    lines=pathlib.Path(sys.argv[1]).read_text().splitlines()
    assert len(lines)==4
    wires=[bytes.fromhex(lines[0]),bytes.fromhex(lines[2])]
    expected=[(699,"6a790ff6ff27dab076fc9a72171b345975e9415eba366d30ac2561792c40f391"),(553,"8af1a564f0618bdef2e8e38b0b333abcb6548ce927c9b2b2324663b3857d565d")]
    count=0
    for i,wire in enumerate(wires):
        assert (len(wire),hashlib.sha256(wire).hexdigest())==expected[i]
        assert lines[1+2*i]==expected[i][1]
        parsed=parse(wire)
        assert repack(parsed)==wire
        lang,cp,flags,meta,shortcuts,rows,cab=parsed
        assert (lang,cp,flags)==((2052,936,3) if i==0 else (1033,1252,0))
        assert meta[3:]==["1.2.3","长名称工具" if i==0 else "Long Example","测试厂商" if i==0 else "Test Vendor","LONGEX23","LongExample233","LongExample233.exe"]
        assert [(s,l,n) for s,l,_,n in rows]==[("LONGEX23.EXE","LongExample233.exe",3),("Empty.txt","Empty.txt",0),("DATA.BIN","数据文件.bin" if i==0 else "Data.bin",5)]
        assert len(shortcuts)==(2 if i==0 else 0)
        if i==0:
            assert [r[1:] for r in shortcuts]==[("LONGEX23","长名称工具")]*2
        assert hashlib.sha256(cab).hexdigest()=="ba64cfb76cb7b7798fc39f650a0f7a560a90f727deef0612adb6d4c7a4d52ad0"
        for n in range(len(wire)):
            reject(wire[:n]); count+=1
        reject(wire+b"\0"); count+=1
        for at in (0,7,8,12,14,16,18,20,22,24,wire.index(b"MSCF"),wire.index(b"MSCF")+40):
            broken=bytearray(wire);broken[at]^=0x80;reject(broken);count+=1
    # Canonical reframe with semantic corruption (not merely a short/trailing buffer).
    p=parse(wires[0]); lang,cp,flags,meta,shortcuts,rows,cab=p
    for index,value in [(1,meta[0]),(3,"01.2.3"),(4,"emoji😀"),(5,"é"),(6,"NUL"),(7,"CON .txt"),(8,"LONGEX23.EXE")]:
        m=meta[:];m[index]=value;reject(repack((lang,cp,flags,m,shortcuts,rows,cab)));count+=1
    for replacement in [("OTHER.BIN",rows[0][1],rows[2][2],rows[2][3]),
                        (rows[0][0],"Other.bin",rows[2][2],rows[2][3]),
                        ("OTHER.BIN","bad|alias",rows[2][2],rows[2][3]),
                        ("OTHER.BIN","CON .bin",rows[2][2],rows[2][3]),
                        ("OTHER.BIN","Other.bin",rows[0][2],rows[2][3]),
                        ("OTHER.BIN","Other.bin",rows[2][2],PAYLOAD_CAP+1)]:
        r=rows[:];r[2]=replacement;reject(repack((lang,cp,flags,meta,shortcuts,r,cab)));count+=1
    reject(repack((lang,cp,flags,meta,[shortcuts[0],shortcuts[0]],rows,cab)));count+=1
    reject(repack((1033,1252,flags,meta,shortcuts,rows,cab)));count+=1
    reject(repack((lang,cp,1,meta,shortcuts,rows,cab)));count+=1
    reject(repack((lang,cp,flags,meta,shortcuts,rows,cab[:-1])));count+=1
    reject(b"x"*(CAP+1));count+=1
    bad=bytearray(wires[0]);bad[bad.index("长名称工具".encode())]=0xff;reject(bad);count+=1
    # Opaque payload bytes are not authenticity; a valid altered byte must
    # parse with a different hash. Actual signature verification is separate.
    altered=bytearray(wires[0]);altered[-1]^=1;parse(altered);assert hashlib.sha256(altered).hexdigest()!=expected[0][1]
    print("WMSI0002 independent strict 2 golden envelopes",expected,"rejections",count,"opaque mutation changes hash; no authentication claim")

if __name__=="__main__": main()
