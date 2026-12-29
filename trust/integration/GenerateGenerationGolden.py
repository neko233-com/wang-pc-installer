#!/usr/bin/env python3
"""Independent synthetic signed releases and trust floor transition; no real key."""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--openssl',required=True,type=pathlib.Path);p.add_argument('--fixture',required=True,type=pathlib.Path);p.add_argument('--wang-constants',required=True,type=pathlib.Path);p.add_argument('--new-fixture',action='store_true');a=p.parse_args();openssl=str(a.openssl.resolve(strict=True))
def sha(v):return hashlib.sha256(v.encode() if isinstance(v,str) else v).hexdigest()
def generate(key,sign):
 kid=sha(bytes.fromhex(key));paths=['App.app/Contents/Info.plist','App.app/Contents/MacOS/App'];product='org.example.generation'
 def policy(rev,v):return '\n'.join(['wang-pc-installer-trust/1',product,'macos-arm64','user','AOT',v,str(rev),key,kid,'0',''])
 def anchor(pol,h):return 'wang-pc-installer-trust-anchor/1\n'+pol.split('\n')[6]+'\n'+sha(pol)+'\n'+h+'\n'+pol
 def release(n,v):
  files=[(paths[0],f'info{n}'),(paths[1],f'app{n}')];m='\n'.join(['wang-pc-installer-manifest/1',product,v,'macos-arm64','user','AOT',paths[1],'','','2',''])+''.join(f'{path}\t{len(data)}\t{sha(data)}\n' for path,data in files)
  msg='wang-pc-installer-signature/1\ned25519\n'+kid+'\n'+m
  return m,sign('release'+str(n),msg),sha(m),sha(msg)
 p1=policy(7,'1.0.0');p2=policy(8,'2.0.0');h1=sha('wang-pc-installer-trust-genesis/1\n'+p1);b1=anchor(p1,h1)
 t='wang-pc-installer-trust-transition/1\ned25519\n'+sha(b1)+'\n'+p2;r='wang-pc-installer-trust-record/1\n'+sha(b1)+'\n'+sign('floor',t)+'\n\n'+p2;b2=anchor(p2,sha('wang-pc-installer-trust-head/1\n'+h1+'\n'+sha(r)+'\n'))
 m1,s1,d1,t1=release(1,'1.0.0');m2,s2,d2,t2=release(2,'2.0.0')
 def receipt(rev,m=''):return 'wang-pc-installer-receipt/1\n'+str(rev)+'\n'+('present\n'+m if m else 'absent\n')
 r0=receipt(0);r1=receipt(1,m1);r2=receipt(2,m2);r3=receipt(3)
 return {'format':'wang-synthetic-generation/1','key':key,'keyId':kid,'policy1':p1,'anchor1':b1,'anchor1Sha':sha(b1),'floorRecord':r,'anchor2':b2,'anchor2Sha':sha(b2),'manifest1':m1,'sig1':s1,'manifest1Sha':d1,'transcript1Sha':t1,'manifest2':m2,'sig2':s2,'manifest2Sha':d2,'transcript2Sha':t2,'receipt0':r0,'receipt0Sha':sha(r0),'receipt1':r1,'receipt1Sha':sha(r1),'receipt2':r2,'receipt2Sha':sha(r2),'receipt3':r3,'receipt3Sha':sha(r3),'signatures':{'release1':s1,'release2':s2,'floor':r.split('\n')[2]}}
with tempfile.TemporaryDirectory(prefix='wang-test-generation-') as td:
 d=pathlib.Path(td);os.chmod(d,0o700);pem=d/'signing.pem';der=d/'public.der'
 def run(cmd):subprocess.run([openssl,*cmd],check=True,timeout=10,capture_output=True)
 if a.new_fixture:
  assert not a.fixture.exists() and not a.wang_constants.exists();run(['genpkey','-algorithm','ED25519','-out',str(pem)]);os.chmod(pem,0o600);run(['pkey','-in',str(pem),'-pubout','-outform','DER','-out',str(der)]);raw=der.read_bytes();assert len(raw)==44 and raw[:12].hex()=='302a300506032b6570032100'
  def sign(name,msg):
   (d/'msg').write_bytes(msg.encode());run(['pkeyutl','-sign','-rawin','-inkey',str(pem),'-in',str(d/'msg'),'-out',str(d/'sig')]);return (d/'sig').read_bytes().hex()
  fixture=generate(raw[12:].hex(),sign);pem.unlink()
  with a.fixture.open('x') as f:json.dump(fixture,f,indent=2);f.write('\n')
 else:
  fixture=json.loads(a.fixture.read_text());der.write_bytes(bytes.fromhex('302a300506032b6570032100'+fixture['key']))
  def verify(name,msg):
   s=fixture['signatures'][name];(d/'msg').write_bytes(msg.encode());(d/'sig').write_bytes(bytes.fromhex(s));run(['pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',str(der),'-in',str(d/'msg'),'-sigfile',str(d/'sig')]);return s
  assert generate(fixture['key'],verify)==fixture
content='// Independent public-only synthetic generation fixture.\n'+''.join('pub const '+k[0].upper()+k[1:]+':string='+json.dumps(v)+';\n' for k,v in fixture.items() if isinstance(v,str) and k!='format')
if a.new_fixture:
 with a.wang_constants.open('x') as f:f.write(content)
else:
 assert a.wang_constants.read_text()==content;print('three independent synthetic release/floor signatures and receipts verified')
