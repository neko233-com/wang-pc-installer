#!/usr/bin/env python3
"""Explicit maintainer-only launch of the exact known benign synthetic marker.
Never accepts arbitrary app byte identities; no LaunchServices, install or
user registration. Verifies public signed fixture, copies to owned temp,
detaches exact read-only DMG, directly executes exact marker entry once.
"""
import argparse,hashlib,json,os,pathlib,plistlib,re,shutil,stat,subprocess,sys,tempfile
p=argparse.ArgumentParser();p.add_argument('--image',required=True,type=pathlib.Path);p.add_argument('--binary',required=True,type=pathlib.Path);p.add_argument('--openssl',required=True,type=pathlib.Path);p.add_argument('--execute-known-marker',action='store_true');a=p.parse_args();assert a.execute_known_marker and os.environ.get('CWANG')=='0'
def sha(data):return hashlib.sha256(data).hexdigest()
base=pathlib.Path(__file__).resolve().parent;golden=base/'SignatureGolden.json'
assert sha(golden.read_bytes())=='46907b86369c64231fb4289d04a472c97401c5d6f1b09b4c9b801ee9391791b5'
image=a.image.resolve(strict=True);binary=a.binary.resolve(strict=True)
assert image.is_file() and binary.is_file() and 512<=image.stat().st_size<=8388608 and binary.stat().st_size==296752 and sha(image.read_bytes())=='0bc17f5600383d5f027425fd6b91c603d762e8a3c17159a3044b07b1ce49d788'
exe=binary.read_bytes();assert len(exe)==296752 and sha(exe)=='b477180f8324d6e0dbbcd3a4b3b4a661cfc171560e090aa7cd87a2d890e54562'
g=json.loads(golden.read_text());assert g['keyId']=='51162aa259da72998bf87d89bf2e2f491f964e5f5c409c3f890745882e3e3850'
subprocess.run([sys.executable,'-B',str(base/'GenerateGolden.py'),'--openssl',str(a.openssl.resolve(strict=True)),'--binary',str(binary),'--fixture',str(golden),'--wang-constants',str(base/'Golden.wang')],check=True,timeout=20)
subprocess.run(['/usr/bin/hdiutil','verify','-nocache',str(image)],check=True,timeout=20)
def attached():
 return [x for x in plistlib.loads(subprocess.check_output(['/usr/bin/hdiutil','info','-plist'],timeout=10)).get('images',[]) if x.get('image-path') and pathlib.Path(x['image-path']).resolve()==image]
assert not attached()
own=pathlib.Path(tempfile.mkdtemp(prefix='wang-signed-marker-dev-'));mount=own/'mount';mount.mkdir();copy=own/'Fixture.app';copy.mkdir();home=own/'home';home.mkdir();whole=None;detached=True
files={'Contents/Info.plist':(g['canonicalInfo'].encode(),0o644),'Contents/MacOS/fixture':(exe,0o755),'Contents/Resources/marker.txt':(b'signed-wang-fixture\n',0o644)}
try:
 try:
  detached=False
  result=subprocess.run(['/usr/bin/hdiutil','attach','-readonly','-nobrowse','-noautoopen','-mountpoint',str(mount),'-plist',str(image)],check=True,timeout=20,capture_output=True)
  entities=plistlib.loads(result.stdout)['system-entities'];disks=[e['dev-entry'] for e in entities if re.fullmatch(r'/dev/disk[0-9]+',e.get('dev-entry',''))];assert len(disks)==1;whole=disks[0]
  mounts=[e for e in entities if e.get('mount-point')];assert len(mounts)==1 and pathlib.Path(mounts[0]['mount-point']).resolve()==mount.resolve()
  info=plistlib.loads(subprocess.check_output(['/usr/sbin/diskutil','info','-plist',str(mount)],timeout=10));assert info.get('Writable') is False
  src=mount/'Fixture.app'
  for rel,(data,mode) in files.items():
   f=src/rel;assert f.is_file() and not f.is_symlink() and f.read_bytes()==data and stat.S_IMODE(f.stat().st_mode)==mode
   dst=copy/rel;dst.parent.mkdir(parents=True,exist_ok=True)
   with dst.open('xb') as out:out.write(data)
   dst.chmod(mode);assert dst.read_bytes()==data and stat.S_IMODE(dst.stat().st_mode)==mode
  plist=plistlib.loads((copy/'Contents/Info.plist').read_bytes());assert plist=={'CFBundleIdentifier':'org.example.fixture','CFBundleExecutable':'fixture','CFBundlePackageType':'APPL','CFBundleVersion':'1.0.0','CFBundleShortVersionString':'1.0.0'}
 finally:
  if whole is None:
   matches=attached()
   if not matches:detached=True
   elif len(matches)==1:
    disks=[e['dev-entry'] for e in matches[0].get('system-entities',[]) if re.fullmatch(r'/dev/disk[0-9]+',e.get('dev-entry',''))]
    if len(disks)==1:whole=disks[0]
  if whole is not None:subprocess.run(['/usr/bin/hdiutil','detach',whole],check=True,timeout=20);detached=True
 assert detached and not os.path.ismount(mount) and not attached()
 entry=copy/'Contents/MacOS/fixture';assert sha(entry.read_bytes())==g['binarySha256']
 result=subprocess.run([str(entry)],cwd=copy,env={'CWANG':'0','PATH':'','HOME':str(home)},timeout=3,capture_output=True)
 assert result.returncode==0 and result.stdout==b'wang-signed-dmg-synthetic-marker\n' and result.stderr==b'',(result.returncode,result.stdout,result.stderr)
 assert sha(image.read_bytes())=='0bc17f5600383d5f027425fd6b91c603d762e8a3c17159a3044b07b1ce49d788' and sha(binary.read_bytes())==g['binarySha256']
 print('exact independently signed synthetic marker copied after readonly mount, detached, direct launch exit0 and expected stdout; no install/registration',flush=True)
finally:
 if detached and not os.path.ismount(mount):shutil.rmtree(own);print('owned developer temp cleaned',not own.exists(),flush=True)
 else:print('owned scratch retained for exact detach review:',own,flush=True)
