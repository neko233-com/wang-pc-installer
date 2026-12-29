#!/usr/bin/env python3
"""Optional maintainer-only OS interoperability test of exact reviewed writer.
Creates a tiny own app fixture, OS raw HFS input, pure Wang UDIF, read-only
owned mount, verified extraction metadata. Never executes or installs app.
"""
import argparse,hashlib,os,pathlib,plistlib,re,stat,subprocess,tempfile,shutil
from VerifyApmUdif import verify
p=argparse.ArgumentParser();p.add_argument('--binary',type=pathlib.Path,required=True);p.add_argument('--sha256',required=True);args=p.parse_args();assert os.environ.get('CWANG')=='0'
exe=args.binary.resolve(strict=True);assert hashlib.sha256(exe.read_bytes()).hexdigest()==args.sha256
root=pathlib.Path(tempfile.mkdtemp(prefix='wang-udif-mac-fixture-'));mount=None;cleanup_safe=True
try:
 volume=root/'volume';app=volume/'WangFixture.app';(app/'Contents/MacOS').mkdir(parents=True);(app/'Contents/Resources').mkdir();home=root/'home';home.mkdir()
 files={'Contents/Info.plist':b'<?xml version="1.0" encoding="UTF-8"?>\n<plist version="1.0"><dict><key>CFBundleIdentifier</key><string>com.example.wang-fixture</string><key>CFBundleExecutable</key><string>WangFixture</string><key>CFBundlePackageType</key><string>APPL</string><key>CFBundleVersion</key><string>1</string></dict></plist>\n','Contents/MacOS/WangFixture':b'#!/bin/sh\nexit 0\n','Contents/Resources/marker.txt':b'synthetic Wang fixture\n'}
 for rel,data in files.items():(app/rel).write_bytes(data)
 (app/'Contents/MacOS/WangFixture').chmod(0o755)
 subprocess.run(['hdiutil','makehybrid','-hfs','-hfs-volume-name','WangFixture','-o',str(root/'source.iso'),str(volume)],check=True,timeout=20,capture_output=True)
 matches=list(root.glob('source.iso*'));assert len(matches)==1 and matches[0].is_file();raw=matches[0];assert 512<=raw.stat().st_size<=8380416 and raw.stat().st_size%512==0
 image=root/'wrapped.dmg';before=hashlib.sha256(raw.read_bytes()).hexdigest();env={'CWANG':'0','PATH':'','HOME':str(home)};cmd=[str(exe),raw.name,image.name,'apm-device']
 first=subprocess.run(cmd,cwd=root,env=env,check=True,timeout=20,capture_output=True);print(first.stdout.decode())
 image_hash=hashlib.sha256(image.read_bytes()).hexdigest();again=subprocess.run(cmd,cwd=root,env=env,timeout=20,capture_output=True);assert again.returncode==3 and b'AlreadyExists' in again.stdout and hashlib.sha256(image.read_bytes()).hexdigest()==image_hash
 verify(raw,image);subprocess.run(['hdiutil','verify','-nocache',str(image)],check=True,timeout=20);mount=root/'mount-owned';mount.mkdir();whole=None
 try:
  cleanup_safe=False
  result=subprocess.run(['hdiutil','attach','-readonly','-nobrowse','-noautoopen','-mountpoint',str(mount),'-plist',str(image)],check=True,capture_output=True,timeout=20)
  entities=plistlib.loads(result.stdout)['system-entities'];disks=[e.get('dev-entry') for e in entities if re.fullmatch(r'/dev/disk[0-9]+',e.get('dev-entry',''))];assert len(disks)==1;whole=disks[0];mounted=[e for e in entities if e.get('mount-point')];assert len(mounted)==1 and pathlib.Path(mounted[0]['mount-point']).resolve()==mount.resolve()
  info=plistlib.loads(subprocess.check_output(['diskutil','info','-plist',str(mount)],timeout=10));assert info.get('Writable') is False or info.get('ReadOnlyVolume') is True or info.get('ReadOnlyMedia') is True
  for rel,data in files.items():assert (mount/'WangFixture.app'/rel).read_bytes()==data
  assert stat.S_IMODE((mount/'WangFixture.app'/'Contents/MacOS/WangFixture').stat().st_mode)&0o111
  print('readonly owned app byte and executable metadata PASS; no execution')
 finally:
  # If an attach succeeded but its response parsing failed, recover only the
  # exact image's returned whole device, never guess or touch other mounts.
  if whole is None:
   info=plistlib.loads(subprocess.check_output(['hdiutil','info','-plist'],timeout=10));matches=[x for x in info.get('images',[]) if x.get('image-path') and pathlib.Path(x['image-path']).resolve()==image.resolve()]
   if not matches:cleanup_safe=True
   if len(matches)==1:
    disks=[e.get('dev-entry') for e in matches[0].get('system-entities',[]) if re.fullmatch(r'/dev/disk[0-9]+',e.get('dev-entry',''))]
    if len(disks)==1:whole=disks[0]
  if whole is not None:
   subprocess.run(['hdiutil','detach',whole],check=True,timeout=20);cleanup_safe=True
  assert hashlib.sha256(raw.read_bytes()).hexdigest()==before and hashlib.sha256(image.read_bytes()).hexdigest()==image_hash
finally:
 if cleanup_safe and (mount is None or not os.path.ismount(mount)):
  shutil.rmtree(root)
 else:
  print('Owned fixture retained; exact detach/custody requires review:',root)
