#!/usr/bin/env python3
"""Independent CLI fixture; writes only small temporary test inputs, no installed app."""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
root=pathlib.Path(__file__).resolve().parent.parent
parser=argparse.ArgumentParser();group=parser.add_mutually_exclusive_group(required=True);group.add_argument('--wang',type=pathlib.Path);group.add_argument('--binary',type=pathlib.Path);parser.add_argument('--wrapper',type=pathlib.Path);args=parser.parse_args()
assert os.environ.get('CWANG')=='0'
base=[str(args.wang.resolve(strict=True)), 'run',str(root/'src/Main.wang'),'--'] if args.wang else [str(args.binary.resolve(strict=True))]
env=dict(os.environ) if args.wang else {'CWANG':'0','PATH':''}
A='a'*64;B='b'*64;C='c'*64
manifest=lambda v,scope,rows:'wang-pc-installer-manifest/1\ncom.example.fixture\n'+v+'\nwindows-x64\n'+scope+'\nAOT\nApp.exe\n\n\n'+str(len(rows))+'\n'+''.join(f'{p}\t{n}\t{h}\n' for p,n,h in rows)
prior=manifest('1.0.0','user',[('App.exe',4,A),('Data/Readme.txt',0,B)])
next_=manifest('2.0.0','user',[('App.exe',5,C),('Data/New.txt',1,A)])
system=manifest('1.0.0','system',[('App.exe',4,A),('Data/Readme.txt',0,B)])
obs=lambda rows:'wang-pc-installer-observations/1\n'+''.join(f'{p}\t{k}\t{n}\t{h}\n' for p,k,n,h in sorted(rows,key=lambda x:x[0].lower()))
with tempfile.TemporaryDirectory(prefix='installer-cli-') as t:
 p=pathlib.Path(t);folder=p/'fixture with spaces';folder.mkdir()
 def put(name,text):path=folder/name;path.write_bytes(text.encode());return str(path.relative_to(p))
 candidate=put('v1.txt',prior);candidate2=put('v2.txt',next_);systemfile=put('system.txt',system)
 receipt=put('receipt.txt','wang-pc-installer-receipt/1\n1\npresent\n'+prior)
 missing=put('missing.txt',obs([('App.exe','missing',0,''),('Data/Readme.txt','missing',0,'')]))
 existing=put('existing.txt',obs([('App.exe','file',4,A),('Data/Readme.txt','file',0,B)]))
 repair=put('repair.txt',obs([('App.exe','missing',0,''),('Data/Readme.txt','file',0,B)]))
 update=put('update.txt',obs([('App.exe','file',4,A),('Data/Readme.txt','file',0,B),('Data/New.txt','missing',0,'')]))
 extra=put('extra.txt',obs([('App.exe','file',4,A),('Data/Readme.txt','file',0,B),('UserSave.dat','file',4,C)]))
 empty=put('empty.txt',obs([]));save=folder/'UserSave.dat';save.write_bytes(b'KEEP')
 bad=put('bad.txt',prior.replace('\t4\t','\t04\t'));large=folder/'large.txt';large.write_bytes(b'x');
 with large.open('r+b') as f:f.truncate(196609)
 link=folder/'redirect.txt';link.symlink_to('v1.txt')
 before={str(f.relative_to(p)):hashlib.sha256(f.read_bytes()).hexdigest() for f in folder.iterdir() if not f.is_symlink()}
 cases=0
 def run(argv,status,verify=lambda o:None,program=base):
  global cases
  r=subprocess.run(program+argv,cwd=p,env=env,capture_output=True,text=True,timeout=8)
  assert r.returncode==status,(argv,r.returncode,r.stdout,r.stderr)
  o=json.loads(r.stdout);assert o['dryRun'] is True and o['executionSupported'] is False;verify(o);cases+=1;return o
 def actions(o,expected):assert [x['action'] for x in o['actions']]==expected,o
 def plan(op,cand,ob,rev='0',rec=None):
  a=[op,'--dry-run','--expected-revision',rev,'--observations',ob]
  a+=['--receipt',rec] if rec else ['--absent-revision',rev]
  if cand:a+=['--candidate',cand]
  return a
 run(['manifest','--manifest',candidate],0,lambda o: o['manifestSha256']==hashlib.sha256(prior.encode()).hexdigest() or (_ for _ in ()).throw(AssertionError(o)))
 run(plan('install',candidate,missing),0,lambda o:actions(o,['WriteNew','WriteNew']))
 run(['install','--candidate','missing'],4)
 run(['install','--dry-run','--dry-run'],2)
 run(['install','--apply'],2)
 run(plan('repair',candidate,repair,'1',receipt),0,lambda o:actions(o,['WriteNew','Keep']))
 run(plan('update',candidate2,update,'1',receipt),0,lambda o:actions(o,['ReplaceOwned','RemoveOwned','WriteNew']))
 run(plan('uninstall',None,existing,'1',receipt),0,lambda o:actions(o,['RemoveOwned','RemoveOwned']))
 run(plan('uninstall',None,extra,'1',receipt),3,lambda o:actions(o,[]))
 run(plan('uninstall',None,empty,'2'),0,lambda o:actions(o,[]))
 run(plan('repair',candidate,repair,'0',receipt),3,lambda o:actions(o,[]))
 run(plan('install',candidate,existing),3,lambda o:actions(o,['Conflict','Conflict']))
 run(['manifest','--manifest',bad],3)
 run(['manifest','--manifest',str(large.relative_to(p))],3)
 run(['manifest','--manifest',str(link.relative_to(p))],3)
 key=bytes(range(32));kid=hashlib.sha256(key).hexdigest();sig=bytes(range(64)).hex();signature=['signature','--manifest',candidate,'--public-key-hex',key.hex(),'--key-id',kid,'--signature-hex',sig]
 run(signature,4,lambda o:o['verificationStatus']=='unsupported_verifier' or (_ for _ in ()).throw(AssertionError(o)))
 signature[6]='0'*64;run(signature,3)
 run(plan('install',systemfile,missing),3)
 run(plan('install',systemfile,missing)+['--allow-system'],0,lambda o:actions(o,['WriteNew','WriteNew']))
 if args.wrapper:
  assert args.binary
  # The reviewed sibling binary and wrapper may be mounted read-only; never
  # copy executable files into the temporary input workspace (often noexec).
  wrapper=args.wrapper.resolve(strict=True);exe=args.binary.resolve(strict=True);assert wrapper.parent==exe.parent and exe.name=='wang-pc-installer'
  run(plan('install',candidate,missing),0,lambda o:actions(o,['WriteNew','WriteNew']),[str(wrapper)])
 after={str(f.relative_to(p)):hashlib.sha256(f.read_bytes()).hexdigest() for f in folder.iterdir() if not f.is_symlink()};assert before==after
 print('CLI',cases,'cases PASS; all inputs unchanged')
