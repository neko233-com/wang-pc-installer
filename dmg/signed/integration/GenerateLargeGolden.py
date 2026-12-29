#!/usr/bin/env python3
"""Optional maintainer synthetic signature fixture; never accept a real app/key."""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--binary',required=True,type=pathlib.Path);p.add_argument('--font',required=True,type=pathlib.Path);p.add_argument('--license',required=True,type=pathlib.Path);p.add_argument('--openssl',required=True,type=pathlib.Path);p.add_argument('--fixture',required=True,type=pathlib.Path);p.add_argument('--wang-constants',required=True,type=pathlib.Path);p.add_argument('--new-fixture',action='store_true');a=p.parse_args()
def sha(data):return hashlib.sha256(data).hexdigest()
def file_digest(path):
 h=hashlib.sha256();fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW)
 try:
  before=os.fstat(fd);n=0
  while True:
   b=os.read(fd,262144)
   if not b:break
   h.update(b);n+=len(b)
  after=os.fstat(fd);assert n==before.st_size==after.st_size and (before.st_ino,before.st_dev,before.st_mtime_ns)==(after.st_ino,after.st_dev,after.st_mtime_ns)
  return n,h.hexdigest()
 finally:os.close(fd)
expected_app=(296752,'b477180f8324d6e0dbbcd3a4b3b4a661cfc171560e090aa7cd87a2d890e54562')
expected_font=(10559284,'d45f67f0a7c0ca3f256950777ce6a61cc7ce5f9696d02900cbbaac25f8aa7d16')
expected_license=(4388,'2053744949540e32c4bc1e2cea901edf80102d694fe52b424f2769aa8fe8bec2')
assert file_digest(a.binary)==expected_app and file_digest(a.font)==expected_font and file_digest(a.license)==expected_license
exe=a.binary.read_bytes();assert exe[:16].hex()=='cffaedfe0c0000010000000002000000'
openssl=str(a.openssl.resolve(strict=True))
product='org.example.fixture';version='1.0.0';entry='Fixture.app/Contents/MacOS/fixture';info='Fixture.app/Contents/Info.plist'
font='Fixture.app/Contents/Resources/fonts/NotoSansSC-Regular.ttf';license='Fixture.app/Contents/Resources/fonts/OFL-NotoSansSC.txt'
canonical_info=('<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict>\n<key>CFBundleIdentifier</key><string>'+product+'</string>\n<key>CFBundleExecutable</key><string>fixture</string>\n<key>CFBundlePackageType</key><string>APPL</string>\n<key>CFBundleVersion</key><string>'+version+'</string>\n<key>CFBundleShortVersionString</key><string>'+version+'</string>\n</dict></plist>\n').encode()
wrong_arch=exe[:4]+bytes.fromhex('07000001')+exe[8:]
def manifest(plist,entry_spec,font_spec=expected_font):
 rows=[(info,len(plist),sha(plist)),(entry,*entry_spec),(font,*font_spec),(license,*expected_license)]
 return 'wang-pc-installer-manifest/1\n'+product+'\n'+version+'\nmacos-arm64\nuser\nAOT\n'+entry+'\n\n\n4\n'+''.join(f'{p}\t{n}\t{h}\n' for p,n,h in rows)
variants={'valid':manifest(canonical_info,expected_app),'wrongInfo':manifest(canonical_info.replace(product.encode(),b'org.example.other'),expected_app),'wrongArchitecture':manifest(canonical_info,(len(wrong_arch),sha(wrong_arch))),'wrongSize':manifest(canonical_info,(expected_app[0]+1,expected_app[1])),'unverifiedResource':manifest(canonical_info,expected_app,(expected_font[0],'f'*64))}
assert sha(variants['valid'].encode())=='b2d6e007382835a6eedde23bdfa11cf5d7dbfa5c43fad5aeb0519a7ee6668ed5'
def transcript(m,k):return ('wang-pc-installer-signature/1\ned25519\n'+k+'\n'+m).encode()
def anchor(key,product_id,floor):
 kid=sha(key);policy='wang-pc-installer-trust/1\n'+product_id+'\nmacos-arm64\nuser\nAOT\n'+floor+'\n7\n'+key.hex()+'\n'+kid+'\n0\n'
 ps=sha(policy.encode());head=sha(('wang-pc-installer-trust-genesis/1\n'+policy).encode())
 c='wang-pc-installer-trust-anchor/1\n7\n'+ps+'\n'+head+'\n'+policy
 return {'canonical':c,'sha256':sha(c.encode()),'policySha256':ps}
def anchors(key):return {'valid':anchor(key,product,'1.0.0'),'floor':anchor(key,product,'2.0.0'),'audience':anchor(key,'org.example.other','1.0.0')}
if a.new_fixture:
 assert not a.fixture.exists() and not a.wang_constants.exists()
 with tempfile.TemporaryDirectory(prefix='wang-large-synthetic-key-') as td:
  d=pathlib.Path(td);private=d/'ephemeral.pem';public=d/'pub.der';os.chmod(d,0o700)
  subprocess.run([openssl,'genpkey','-algorithm','ED25519','-out',str(private)],check=True,timeout=10);os.chmod(private,0o600)
  subprocess.run([openssl,'pkey','-in',str(private),'-pubout','-outform','DER','-out',str(public)],check=True,timeout=10)
  der=public.read_bytes();assert len(der)==44 and der[:12].hex()=='302a300506032b6570032100'
  key=der[12:];kid=sha(key);rows={}
  for name,m in variants.items():
   t=transcript(m,kid);(d/'msg').write_bytes(t)
   subprocess.run([openssl,'pkeyutl','-sign','-inkey',str(private),'-rawin','-in',str(d/'msg'),'-out',str(d/'sig')],check=True,timeout=10)
   s=(d/'sig').read_bytes();assert len(s)==64
   rows[name]={'manifest':m,'manifestSha256':sha(m.encode()),'transcriptSha256':sha(t),'signatureHex':s.hex()}
  private.unlink()
  result={'format':'wang-synthetic-signed-hfsx16/1','keyId':kid,'publicKeyHex':key.hex(),'canonicalInfo':canonical_info.decode(),'entryPrefixSha256':sha(exe[:65568]),'variants':rows,'anchors':anchors(key)}
  with a.fixture.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
else:
 result=json.loads(a.fixture.read_text());key=bytes.fromhex(result['publicKeyHex']);kid=sha(key)
 assert result['keyId']==kid and result['canonicalInfo'].encode()==canonical_info and result['entryPrefixSha256']==sha(exe[:65568]) and result['anchors']==anchors(key)
 with tempfile.TemporaryDirectory(prefix='wang-large-public-verify-') as td:
  d=pathlib.Path(td);public=d/'pub.der';public.write_bytes(bytes.fromhex('302a300506032b6570032100')+key)
  for name,m in variants.items():
   row=result['variants'][name];t=transcript(m,kid);assert row['manifest']==m and row['manifestSha256']==sha(m.encode()) and row['transcriptSha256']==sha(t)
   (d/'msg').write_bytes(t);(d/'sig').write_bytes(bytes.fromhex(row['signatureHex']))
   subprocess.run([openssl,'pkeyutl','-verify','-pubin','-inkey',str(public),'-keyform','DER','-rawin','-in',str(d/'msg'),'-sigfile',str(d/'sig')],check=True,timeout=10,capture_output=True)
 print('five independent public synthetic signatures, three provisioned anchor digests and exact four payload declarations verified')
def lit(x):return json.dumps(x,ensure_ascii=True)
lines=['// Public synthetic fixture only, generated independently. No private key.']
for k,v in [('KeyId',result['keyId']),('Info',result['canonicalInfo']),('EntryPrefixSha',result['entryPrefixSha256'])]:lines.append(f'pub const {k}:string={lit(v)};')
for name,row in result['variants'].items():
 n=name[0].upper()+name[1:]
 for suffix,k in [('Manifest','manifest'),('ManifestSha','manifestSha256'),('Signature','signatureHex'),('TranscriptSha','transcriptSha256')]:lines.append(f'pub const {n}{suffix}:string={lit(row[k])};')
for name,row in result['anchors'].items():
 n=name[0].upper()+name[1:]
 for suffix,k in [('Anchor','canonical'),('AnchorSha','sha256'),('PolicySha','policySha256')]:lines.append(f'pub const {n}{suffix}:string={lit(row[k])};')
content='\n'.join(lines)+'\n'
if a.new_fixture:
 with a.wang_constants.open('x') as f:f.write(content)
else:assert a.wang_constants.read_text()==content
