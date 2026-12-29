#!/usr/bin/env python3
"""Optional maintainer generation using exact Wang checked source, no native build."""
import argparse,pathlib,subprocess,sys
root=pathlib.Path(__file__).resolve().parent.parent
p=argparse.ArgumentParser();p.add_argument('--wang-root',required=True,type=pathlib.Path);p.add_argument('--wang',required=True,type=pathlib.Path);p.add_argument('--project',type=pathlib.Path,default=root);p.add_argument('--check',action='store_true');a=p.parse_args()
wangroot=a.wang_root.resolve(strict=True)
cmd=[sys.executable,'-B',str(wangroot/'scripts/build-external-api-reference.py'),'--wang',str(a.wang.resolve(strict=True)),'--project',str(a.project.resolve(strict=True)),'--metadata',str(root/'docs/Metadata.json'),'--profile','wang-pc-installer-signed-dmg-api']
if a.check:cmd.append('--check')
subprocess.run(cmd,check=True,cwd=wangroot,timeout=60)
for name in ('inventory.json','search.json','en/index.html','zh-CN/index.html'):
 src=wangroot/'build/external-api-reference/wang-pc-installer-signed-dmg-api'/name;dest=root/'docs/api'/name;data=src.read_bytes();assert len(data)<=4*1024*1024
 if a.check:assert dest.read_bytes()==data
 else:dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
