#!/usr/bin/env python3
"""Optional independent JSON/argv/no-write gate using only public synthetic fixture.
No launch, installation or protected authority. One exact reviewed binary.
"""
import argparse,hashlib,json,os,pathlib,subprocess,tempfile
p=argparse.ArgumentParser();p.add_argument('--binary',required=True,type=pathlib.Path);p.add_argument('--sha256',required=True);p.add_argument('--wrapper-smoke',action='store_true');p.add_argument('--sibling-sha256');a=p.parse_args();assert os.environ.get('CWANG')=='0'
exe=a.binary.resolve(strict=True);assert hashlib.sha256(exe.read_bytes()).hexdigest()==a.sha256
if a.wrapper_smoke:assert a.sibling_sha256 and hashlib.sha256((exe.parent/'wang-pc-installer-preview').read_bytes()).hexdigest()==a.sibling_sha256
g=json.loads((pathlib.Path(__file__).resolve().parents[2]/'integration/GenerationGolden.json').read_text())
def sha(data):return hashlib.sha256(data).hexdigest()
def obs(manifest,missing):
 lines=manifest.splitlines();count=int(lines[9]);out='wang-pc-installer-observations/1\n'
 for line in lines[10:10+count]:
  path,size,digest=line.split('\t');out+=path+'\t'+('missing\t0\t' if missing else 'file\t'+size+'\t'+digest)+'\n'
 return out
with tempfile.TemporaryDirectory(prefix='wang-preview-fixture-') as td:
 root=pathlib.Path(td);home=root/'home';home.mkdir();path=root/'inputs with spaces';path.mkdir()
 content={'receipt0':g['receipt0'],'receipt1':g['receipt1'],'receipt2':g['receipt2'],'receipt3':g['receipt3'],'anchor1':g['anchor1'],'anchor2':g['anchor2'],'manifest1':g['manifest1'],'manifest2':g['manifest2'],'floor':g['floorRecord'],'oldObs':obs(g['manifest1'],False),'newObs':obs(g['manifest2'],False),'missingObs':obs(g['manifest1'],True),'emptyObs':'wang-pc-installer-observations/1\n','badObs':'bad\n'}
 for k,v in content.items():(path/k).write_text(v)
 (path/'invalidUtf8').write_bytes(b'\xff');(path/'link').symlink_to('receipt1')
 def label(k):return str((path/k).relative_to(root))
 def snapshot():return {str(x.relative_to(root)):(x.readlink().as_posix() if x.is_symlink() else sha(x.read_bytes()) if x.is_file() else 'dir') for x in root.rglob('*')}
 count=0
 def run(args,code,error=None):
  global count
  before=snapshot();r=subprocess.run([str(exe),*args],cwd=root,env={'CWANG':'0','PATH':'','HOME':str(home)},capture_output=True,timeout=15)
  assert r.returncode==code and not r.stderr,(args,r.returncode,r.stdout,r.stderr)
  j=json.loads(r.stdout);assert j['schema']=='wang-installer-preview/1' and j['dryRun'] and j['independentAuthorityRequired']
  for flag in ['executionSupported','protectedCommitSupported','protectedAuthorityVerified','physicalStageVerified','actionsPerformed','launchAllowed']:assert j[flag] is False,(args,flag)
  assert (j['ok'] is True)==(code==0)
  if error is not None:assert j['error']==error,(args,j)
  assert before==snapshot(),('mutated inputs',args)
  count+=1;return j
 def argument(cmd,op,receipt,anchor,manifest,signature,obs_key):
  args=[cmd,'--dry-run','--operation',op,'--receipt',label(receipt),'--expected-receipt-sha256',g[receipt+'Sha'],'--expected-revision',g[receipt].splitlines()[1],'--anchor',label(anchor),'--expected-anchor-sha256',g[anchor+'Sha'],'--observations',label(obs_key)]
  if manifest:args+=['--candidate',label(manifest),'--key-id',g['keyId'],'--signature-hex',g[signature]]
  return args
 def change(args,k,v):
  a=args.copy();a[a.index(k)+1]=v;return a
 if a.wrapper_smoke:
  run(['help'],0);j=run(argument('stage-preview','update','receipt1','anchor1','manifest2','sig2','oldObs'),0);assert j['floorAdvanceRequired'] and j['status']=='stage_only_dry_run';print(f'sibling wrapper smoke {count}/{count}, exact input snapshots unchanged');raise SystemExit(0)
 schema=run(['schema'],0);assert schema==run(['--schema'],0) and schema['contract']=='wang-installer-preview/schema/1'
 assert schema['limits']=={'arguments':40,'argumentChars':4096,'jsonOutput':524288,'candidate':196608,'receipt':196736,'observations':524288,'anchorOrFloorRecord':9000,'intent':2048}
 common={'--dry-run','--operation','--receipt','--expected-receipt-sha256','--expected-revision','--anchor','--expected-anchor-sha256','--observations','--candidate','--key-id','--signature-hex'}
 expect={'stage-preview':common,'generation-preview':common,'intent-preview':common|{'--target-key-id','--target-signature-hex','--floor-record'},'recovery-preview':{'--dry-run','--intent','--expected-intent-sha256','--observed-anchor','--expected-observed-anchor-sha256','--observed-receipt','--expected-observed-receipt-sha256','--observed-stage-manifest-sha256'}}
 assert len(schema['commands'])==4 and {c['name'] for c in schema['commands']}==set(expect)
 for c in schema['commands']:
  opts={o['name']:o for o in c['options']};assert set(opts)==expect[c['name']] and len(opts)==len(c['options']) and opts['--dry-run']['required']
  if c['name']=='generation-preview':assert opts['--candidate']['forbiddenWhen']=='operation_uninstall' and opts['--signature-hex']['hexChars']==128 and 'uninstall' in c['operations']
  if c['name']=='intent-preview':assert opts['--floor-record']['requiredWhen']=='signed_floor_advance_required' and opts['--floor-record']['maxInputBytes']==9000
  if c['name']=='recovery-preview':assert opts['--observed-stage-manifest-sha256']['requiredWhen']=='optional_diagnostic_only' and not c['operations']
  for other in {'--target-key-id','--floor-record','--observed-anchor','--candidate'}-set(opts):assert other not in opts
 def raw_schema(arg):
  r=subprocess.run([str(exe),arg],cwd=root,env={'CWANG':'0','PATH':'','HOME':str(home)},capture_output=True,timeout=10);assert r.returncode==0 and not r.stderr;return r.stdout
 before=snapshot();assert raw_schema('schema')==raw_schema('--schema')==raw_schema('schema') and before==snapshot()
 run(['schema','--dry-run'],2,'usage')
 run(['help'],0);run(['stage-preview'],4,'explicit_dry_run_required');run(['stage-preview','--apply'],4,'execution_unavailable');run(['install'],2,'unsupported_command')
 run(['stage-preview','--dry-run','--dry-run'],2,'duplicate_option');run(['stage-preview','--operation','--dry-run'],2,'unexpected_or_missing_option');run(['stage-preview','--unknown','bad','--dry-run'],2,'unexpected_or_missing_option')
 st=argument('stage-preview','update','receipt1','anchor1','manifest2','sig2','oldObs')
 j=run(st,0);assert j['status']=='stage_only_dry_run' and j['floorAdvanceRequired'] and j['proposedActiveReceiptSha256']==g['receipt2Sha'] and len(j['steps'])==3
 reversed_args=[st[0],'--dry-run'];pairs=[st[i:i+2] for i in range(2,len(st),2)]
 for pair in reversed(pairs):reversed_args+=pair
 assert run(reversed_args,0)['planSha256']==j['planSha256']
 run(change(st,'--expected-receipt-sha256','0'*64),3,'receipt_digest_mismatch')
 run(change(st,'--expected-anchor-sha256','0'*64),3,'protected_anchor_mismatch')
 run(change(st,'--expected-anchor-sha256','x'),2,'required_expected_digests')
 run(change(st,'--signature-hex',g['sig1']),3,'signature_mismatch')
 run(change(st,'--receipt',label('missing')),3,'canonical_input')
 run(change(st,'--receipt','x'*4097),2,'argument_limit')
 run(change(st,'--receipt',label('link')),3,'canonical_input')
 run(change(st,'--candidate',label('invalidUtf8')),3,'candidate_input')
 run(change(st,'--observations',label('badObs')),3,'observation_header')
 plan=argument('generation-preview','update','receipt1','anchor2','manifest2','sig2','oldObs');j=run(plan,0);assert j['nextReceiptSha256']==g['receipt2Sha'] and j['activationCasRequired'] and j['stageRequired']
 run(change(plan,'--expected-revision','0'),3,'receipt_revision_mismatch')
 run(argument('generation-preview','update','receipt1','anchor1','manifest2','sig2','oldObs'),3,'advance_protected_floor_first')
 j=run(argument('generation-preview','install','receipt0','anchor1','manifest1','sig1','missingObs'),0);assert j['nextReceiptSha256']==g['receipt1Sha']
 j=run(argument('generation-preview','repair','receipt1','anchor1','manifest1','sig1','missingObs'),0);assert j['stageRequired'] and j['retainPriorGeneration']
 j=run(argument('generation-preview','install','receipt1','anchor1','manifest1','sig1','oldObs'),0);assert j['status']=='no_change' and not j['stageRequired']
 j=run(argument('generation-preview','uninstall','receipt2','anchor2',None,None,'newObs'),0);assert j['nextReceiptSha256']==g['receipt3Sha'] and j['steps'][2]=='RemoveOnlyExactOwnedFilesAfterCommit'
 run(argument('generation-preview','uninstall','receipt2','anchor2','manifest2','sig2','newObs'),2,'uninstall_has_candidate')
 ip=argument('intent-preview','update','receipt1','anchor1','manifest2','sig2','oldObs')+['--target-key-id',g['keyId'],'--target-signature-hex',g['sig2'],'--floor-record',label('floor')]
 j=run(ip,0);assert j['status']=='combined_intent_dry_run' and j['targetAnchorSha256']==g['anchor2Sha'] and j['targetReceiptSha256']==g['receipt2Sha']
 (path/'intent').write_text(j['intentCanonical']);(path/'inactive').write_text(j['inactiveReceiptCanonical']);ih=j['intentSha256'];inactive=j['inactiveReceiptSha256'];assert sha((path/'intent').read_bytes())==ih
 def recovery(anchor,receipt,rh,stage=None):
  args=['recovery-preview','--dry-run','--intent',label('intent'),'--expected-intent-sha256',ih,'--observed-anchor',label(anchor),'--expected-observed-anchor-sha256',g[anchor+'Sha'],'--observed-receipt',label(receipt),'--expected-observed-receipt-sha256',rh]
  if stage:args+=['--observed-stage-manifest-sha256',stage]
  return args
 assert run(recovery('anchor1','receipt1',g['receipt1Sha']),0)['status']=='prior_authority_state'
 j=run(recovery('anchor1','receipt1',g['receipt1Sha'],g['manifest2Sha']),0);assert j['stageDigestMatches'] and j['reverifyStageRequired'] and not j['replayAllowed']
 j=run(recovery('anchor2','receipt1',g['receipt1Sha'],g['manifest2Sha']),0);assert j['status']=='split_floor_advanced' and j['activeReceiptBelowFloor'] and j['proposedInactiveReceiptSha256']==inactive
 assert run(recovery('anchor1','receipt2',g['receipt2Sha']),0)['status']=='split_activation_before_floor'
 assert run(recovery('anchor1','inactive',inactive),0)['status']=='prior_floor_inactive'
 assert run(recovery('anchor2','inactive',inactive),0)['status']=='target_floor_inactive'
 assert run(recovery('anchor2','receipt2',g['receipt2Sha'],g['manifest2Sha']),0)['status']=='target_authority_state'
 assert run(recovery('anchor2','receipt2',g['receipt2Sha']),0)['nextIntent']=='reconcile_missing_target_before_any_launch'
 run(recovery('anchor2','receipt3',g['receipt3Sha']),3,'unexpected_authority_state')
 run(change(recovery('anchor1','receipt1',g['receipt1Sha']),'--expected-intent-sha256','0'*64),3,'intent_digest_mismatch')
 run(change(recovery('anchor1','receipt1',g['receipt1Sha']),'--expected-observed-receipt-sha256','0'*64),3,'observed_receipt_mismatch')
 print(f'external JSON preview cases {count}/{count}, exact input snapshots unchanged; no writes/actions')
