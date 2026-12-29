import hashlib, struct, pathlib, json, re, sys
G=pathlib.Path(__file__).parent/'Golden.wang'
if len(sys.argv)!=2: raise SystemExit('usage: PrepareRawFixtures.py NEW_DIRECTORY')
D=pathlib.Path(sys.argv[1])
gold={k:json.loads(v) for k,v in re.findall(r'^pub const (\w+):string=(.*);$',G.read_text(),re.M)}
def sha(data):return hashlib.sha256(data).hexdigest()
def manifest(paths):
    return "wang-pc-installer-manifest/1\ncom.example.fixture\n1.2.3\nwindows-x64\nuser\nAOT\n"+paths[0][0]+"\n\n\n"+str(len(paths))+"\n"+''.join(f'{p}\t{len(b)}\t{sha(b)}\n' for p,b in paths)
files=[('App.exe',b'MZ-synthetic-not-executable'),('Data/empty.bin',b''),('Data/window.bin',b'abc'*90000)] # > one bounded window, generated fixture
m=manifest(files); pid='com.example.fixture'
meta=(f'wang-pc-setup-recipe/1\nproduct\t{pid}\nname\t{pid}\nversion\t1.2.3\npublisher\t{pid}\ndescription\t\nexe\tApp.exe\nicon\t\ninstall_dir\t{pid}\nshortcut\t{pid}\nreg_root\tSoftware\\{pid}\\{pid}\ncapability_name\t{pid}\nprog_id\tcom.{pid}.file\next\t.dat\nassoc_desc\t{pid}\nlegacy_prog_id\t\nlegacy_uninstall_key\t\nlegacy_ext\t\n'+''.join(f'file\t{p}\n' for p,b in files)).encode()
def container(mode):
    md=meta if mode!='identity' else meta.replace(b'1.2.3',b'1.2.4')
    payload=b'WPCIPAY1'+struct.pack('<II',1,len(md))+md+struct.pack('<I',len(files))
    for i,(p,b) in enumerate(files):
        name=p.encode() if mode!='table' or i!=0 else b'Bad.exe'
        hash=sha(b.hex().encode()) if mode!='legacy' or i!=0 else '00'*32
        payload+=struct.pack('<I',len(name))+name+struct.pack('<QQI',len(b),len(b),3 if mode=='compressed' and i==0 else 0)+bytes.fromhex(hash)
    payload+=b''.join(b for p,b in files)
    stub=b'MZ'+b'\0'*62
    return stub+payload+b'WPCISET1'+struct.pack('<QQ',len(stub),len(payload))+bytes.fromhex(sha(payload.hex().encode())),sha(payload)
if manifest(files)!=gold['Candidate'] or meta.decode()!=gold['Recipe']:
    raise SystemExit('golden identity mismatch')
D.mkdir(exist_ok=False)
for mode in ['valid','identity','table','legacy','compressed']:
    b,payloadsha=container(mode)
    prefix=mode.capitalize()
    if manifest([('Container/Setup.exe',b)])!=gold[prefix+'Manifest'] or payloadsha!=gold[prefix+'PayloadSha']:
        raise SystemExit('golden fixture mismatch')
    (D/f'{mode}.bin').write_bytes(b)
b,_=container('valid');b=bytearray(b);b[10]^=1
(D/'tamper.bin').write_bytes(b)
print('6 synthetic raw containers; exact signed manifest digests checked, no executable payload')
