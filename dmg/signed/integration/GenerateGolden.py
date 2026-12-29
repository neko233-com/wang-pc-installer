#!/usr/bin/env python3
"""Optional independent maintainer Ed25519 fixture. Never use a real key.
Default check uses public data only. --new-fixture requires exact synthetic
stock Mach-O bytes and a new output path: never replaces existing fixtures.
"""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--binary',type=pathlib.Path,required=True);p.add_argument('--fixture',type=pathlib.Path,required=True);p.add_argument('--new-fixture',action='store_true');p.add_argument('--openssl',required=True,type=pathlib.Path);p.add_argument('--wang-constants',type=pathlib.Path);a=p.parse_args()
openssl=str(a.openssl.resolve(strict=True));exe=a.binary.read_bytes();assert 128<=len(exe)<=1024*1024 and exe[:16].hex()=='cffaedfe0c0000010000000002000000'
def sha(data):return hashlib.sha256(data).hexdigest()
product='org.example.fixture';version='1.0.0';entry='Fixture.app/Contents/MacOS/fixture';info='Fixture.app/Contents/Info.plist';marker='Fixture.app/Contents/Resources/marker.txt'
canonical_info=('<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict>\n<key>CFBundleIdentifier</key><string>'+product+'</string>\n<key>CFBundleExecutable</key><string>fixture</string>\n<key>CFBundlePackageType</key><string>APPL</string>\n<key>CFBundleVersion</key><string>'+version+'</string>\n<key>CFBundleShortVersionString</key><string>'+version+'</string>\n</dict></plist>\n').encode()
def manifest(plist,bin):
    files=[(info,plist),(entry,bin),(marker,b'signed-wang-fixture\n')]
    return 'wang-pc-installer-manifest/1\n'+product+'\n'+version+'\nmacos-arm64\nuser\nAOT\n'+entry+'\n\n\n3\n'+''.join(f'{path}\t{len(data)}\t{sha(data)}\n' for path,data in files)
variants={'valid':(canonical_info,exe),'wrongId':(canonical_info.replace(product.encode(),b'org.example.other'),exe),'wrongVersion':(canonical_info.replace(b'1.0.0',b'9.0.0'),exe),'wrongExecutable':(canonical_info.replace(b'<string>fixture</string>',b'<string>other</string>'),exe),'extraXml':(canonical_info.replace(b'</dict>',b'<key>Extra</key><string>no</string></dict>'),exe),'wrongArchitecture':(canonical_info,exe[:4]+bytes.fromhex('07000001')+exe[8:])}
def transcript(m,k):return ('wang-pc-installer-signature/1\ned25519\n'+k+'\n'+m).encode()
if a.new_fixture:
    assert not a.fixture.exists()
    with tempfile.TemporaryDirectory(prefix='wang-synthetic-signing-') as td:
        d=pathlib.Path(td);private=d/'test-only.pem';public=d/'pub.der';os.chmod(d,0o700)
        subprocess.run([openssl,'genpkey','-algorithm','ED25519','-out',str(private)],check=True,timeout=10);os.chmod(private,0o600)
        subprocess.run([openssl,'pkey','-in',str(private),'-pubout','-outform','DER','-out',str(public)],check=True,timeout=10)
        pk=public.read_bytes();assert pk[:12].hex()=='302a300506032b6570032100' and len(pk)==44
        key=pk[12:];kid=sha(key);rows={}
        for name,(plist,bin) in variants.items():
            m=manifest(plist,bin);t=transcript(m,kid);(d/'message').write_bytes(t);sig=d/'signature'
            subprocess.run([openssl,'pkeyutl','-sign','-inkey',str(private),'-rawin','-in',str(d/'message'),'-out',str(sig)],check=True,timeout=10)
            b=sig.read_bytes();assert len(b)==64;rows[name]={'manifest':m,'manifestSha256':sha(m.encode()),'transcriptSha256':sha(t),'signatureHex':b.hex()}
        private.unlink()
        result={'format':'wang-synthetic-signed-dmg/1','binarySha256':sha(exe),'binaryBytes':len(exe),'productId':product,'version':version,'publicKeyHex':key.hex(),'keyId':kid,'canonicalInfo':canonical_info.decode(),'variants':rows}
        with a.fixture.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
else:
    result=json.loads(a.fixture.read_text());assert result['binarySha256']==sha(exe) and result['binaryBytes']==len(exe)
    key=bytes.fromhex(result['publicKeyHex']);kid=sha(key);assert kid==result['keyId'];assert result['canonicalInfo'].encode()==canonical_info
    with tempfile.TemporaryDirectory(prefix='wang-public-verify-') as td:
        d=pathlib.Path(td);public=d/'pub.der';public.write_bytes(bytes.fromhex('302a300506032b6570032100')+key)
        for name,(plist,bin) in variants.items():
            m=manifest(plist,bin);row=result['variants'][name];t=transcript(m,kid);assert row['manifest']==m and row['manifestSha256']==sha(m.encode()) and row['transcriptSha256']==sha(t)
            (d/'message').write_bytes(t);(d/'signature').write_bytes(bytes.fromhex(row['signatureHex']))
            subprocess.run([openssl,'pkeyutl','-verify','-pubin','-inkey',str(public),'-keyform','DER','-rawin','-in',str(d/'message'),'-sigfile',str(d/'signature')],check=True,timeout=10,capture_output=True)
    print('six independent public Ed25519 signatures and canonical manifests verified')

if a.wang_constants is not None:
    def lit(x):return json.dumps(x,ensure_ascii=True)
    lines=['// Generated from public-only SignatureGolden.json; no private key.']
    for k,x in [('Key',result['publicKeyHex']),('KeyId',result['keyId']),('BinarySha',result['binarySha256']),('Info',result['canonicalInfo'])]:lines.append(f'pub const {k}:string={lit(x)};')
    for key,row in result['variants'].items():
        name=key[0].upper()+key[1:]
        for suffix,k in [('Manifest','manifest'),('ManifestSha','manifestSha256'),('Signature','signatureHex'),('TranscriptSha','transcriptSha256')]:lines.append(f'pub const {name}{suffix}:string={lit(row[k])};')
    content='\n'.join(lines)+'\n'
    if a.new_fixture:
        with a.wang_constants.open('x') as f:f.write(content)
    else:assert a.wang_constants.read_text()==content
