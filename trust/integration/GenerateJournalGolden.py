#!/usr/bin/env python3
"""Independent synthetic publisher journal fixture; public results only."""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--openssl',required=True,type=pathlib.Path);p.add_argument('--fixture',required=True,type=pathlib.Path);p.add_argument('--wang-constants',required=True,type=pathlib.Path);p.add_argument('--new-fixture',action='store_true');a=p.parse_args();openssl=str(a.openssl.resolve(strict=True))
def sha(v):return hashlib.sha256(v.encode() if isinstance(v,str) else v).hexdigest()
def policy(key,rev,floor,revoked=(),target='macos-arm64'):
 return '\n'.join(['wang-pc-installer-trust/1','org.example.fixture',target,'user','AOT',floor,str(rev),key,sha(bytes.fromhex(key)),str(len(revoked)),*revoked,''])
def anchor(p,h):return 'wang-pc-installer-trust-anchor/1\n'+p.split('\n')[6]+'\n'+sha(p)+'\n'+h+'\n'+p
def make(old,new,sign):
 oid=sha(bytes.fromhex(old));nid=sha(bytes.fromhex(new));p0=policy(old,7,'1.0.0');a0=anchor(p0,sha('wang-pc-installer-trust-genesis/1\n'+p0));rows={}
 def step(name,prior,n,old_name,new_name=None):
  t='wang-pc-installer-trust-transition/1\ned25519\n'+sha(prior)+'\n'+n
  accept='wang-pc-installer-trust-acceptance/1\ned25519\n'+sha(t)+'\n'+n.split('\n')[8]+'\n' if new_name else ''
  s1=sign(name,'old',old_name,t);s2=sign(name,'new',new_name,accept) if new_name else ''
  r='wang-pc-installer-trust-record/1\n'+sha(prior)+'\n'+s1+'\n'+s2+'\n'+n
  b=anchor(n,sha('wang-pc-installer-trust-head/1\n'+prior.split('\n')[3]+'\n'+sha(r)+'\n'))
  rows[name]={'nextPolicy':n,'oldSignature':s1,'newSignature':s2,'transcript':t,'acceptance':accept,'record':r,'recordSha256':sha(r),'nextAnchor':b,'nextAnchorSha256':sha(b)};return b
 a1=step('raise',a0,policy(old,8,'1.1.0'),'old');a2=step('rotate',a1,policy(new,9,'1.2.0',(oid,)),'old','new');step('later',a2,policy(new,10,'1.3.0',(oid,)),'new');step('fork',a0,policy(old,8,'2.0.0'),'old')
 return {'format':'wang-synthetic-trust-journal/1','oldKey':old,'newKey':new,'oldKeyId':oid,'newKeyId':nid,'genesisPolicy':p0,'genesisAnchor':a0,'genesisSha256':sha(a0),'steps':rows,'badPolicies':{'floor':policy(new,10,'1.0.0',(oid,)),'revocation':policy(new,10,'1.3.0'),'skip':policy(new,11,'1.3.0',(oid,)),'audience':policy(new,10,'1.3.0',(oid,),target='windows-x64'),'unrevokedRotation':policy(new,9,'1.2.0'),'activeRevoked':policy(new,10,'1.3.0',tuple(sorted([oid,nid])))}}
with tempfile.TemporaryDirectory(prefix='wang-test-journal-') as td:
 d=pathlib.Path(td);os.chmod(d,0o700)
 def pem(name):return d/(name+'.pem')
 def der(name):return d/(name+'.der')
 def run(cmd):subprocess.run([openssl,*cmd],check=True,timeout=10,capture_output=True)
 if a.new_fixture:
  assert not a.fixture.exists() and not a.wang_constants.exists();keys={}
  for name in ['old','new']:
   run(['genpkey','-algorithm','ED25519','-out',str(pem(name))]);os.chmod(pem(name),0o600);run(['pkey','-in',str(pem(name)),'-pubout','-outform','DER','-out',str(der(name))]);b=der(name).read_bytes();assert len(b)==44 and b[:12].hex()=='302a300506032b6570032100';keys[name]=b[12:].hex()
  def sign(step,which,key,message):
   (d/'message').write_bytes(message.encode());run(['pkeyutl','-sign','-rawin','-inkey',str(pem(key)),'-in',str(d/'message'),'-out',str(d/'sig')]);b=(d/'sig').read_bytes();assert len(b)==64;return b.hex()
  result=make(keys['old'],keys['new'],sign)
  for name in keys:pem(name).unlink()
  with a.fixture.open('x') as f:json.dump(result,f,indent=2);f.write('\n')
 else:
  result=json.loads(a.fixture.read_text())
  for name in ['old','new']:der(name).write_bytes(bytes.fromhex('302a300506032b6570032100'+result[name+'Key']))
  def verify(step,which,key,message):
   sig=result['steps'][step][which+'Signature'];(d/'message').write_bytes(message.encode());(d/'sig').write_bytes(bytes.fromhex(sig));run(['pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',str(der(key)),'-in',str(d/'message'),'-sigfile',str(d/'sig')]);return sig
  assert make(result['oldKey'],result['newKey'],verify)==result
lines=['// Independent public-only signed journal fixture; no private keys.']
def add(k,v):lines.append('pub const '+k[0].upper()+k[1:]+':string='+json.dumps(v)+';')
for k in ['oldKey','newKey','oldKeyId','newKeyId','genesisPolicy','genesisAnchor','genesisSha256']:add(k,result[k])
for step,row in result['steps'].items():
 for k,v in row.items():add(step+k[0].upper()+k[1:],v)
for k,v in result['badPolicies'].items():add('Bad'+k[0].upper()+k[1:],v)
content='\n'.join(lines)+'\n'
if a.new_fixture:
 with a.wang_constants.open('x') as f:f.write(content)
else:
 assert a.wang_constants.read_text()==content;print('five independent public signature proofs and canonical journal/anchor bytes verified')
