#!/usr/bin/env python3
"""Independent canonical transcript/digest fixture; synthetic public bytes, no private key or signer."""
import hashlib,pathlib,sys
root=pathlib.Path(__file__).resolve().parent.parent
key=bytes(range(32));signature=bytes(range(64));kid=hashlib.sha256(key).hexdigest()
canonical='wang-pc-installer-manifest/1\ncom.example.fixture\n1.0.0\nwindows-x64\nuser\nAOT\nApp.exe\n\n\n2\nApp.exe\t4\t'+'a'*64+'\nData/Readme.txt\t0\t'+'b'*64+'\n'
manifest=hashlib.sha256(canonical.encode()).hexdigest()
transcript='wang-pc-installer-signature/1\ned25519\n'+kid+'\n'+canonical
transcript_hash=hashlib.sha256(transcript.encode()).hexdigest()
obs='wang-pc-installer-observations/1\nApp.exe\tmissing\t0\t\nData/Readme.txt\tmissing\t0\t\n'
obs_hash=hashlib.sha256(obs.encode()).hexdigest()
actions='wang-pc-installer-actions/1\nApp.exe\tWriteNew\tRemoveNewIfExact\t-1\t\t4\t'+'a'*64+'\nData/Readme.txt\tWriteNew\tRemoveNewIfExact\t-1\t\t0\t'+'b'*64+'\n'
plan=hashlib.sha256(('wang-pc-installer-plan/1\ninstall\ncom.example.fixture\nwindows-x64\nuser\n0\n1\n\n'+manifest+'\n'+obs_hash+'\n'+actions).encode()).hexdigest()
s=f'''// Generated independent transcript golden, no signature verification claim.
import "../src/Lib.wang" as installer;
import jsonwire;
fn candidate()->installer.Manifest{{const files:List<installer.PackageFile> = List.New();files.Push(new installer.PackageFile{{Path:"App.exe",Size:4,Sha256:"{'a'*64}"}});files.Push(new installer.PackageFile{{Path:"Data/Readme.txt",Size:0,Sha256:"{'b'*64}"}});return installer.BuildUserManifest("com.example.fixture","1.0.0","windows-x64","AOT","App.exe","","",files);}}
fn missing()->List<installer.FileObservation>{{const o:List<installer.FileObservation> = List.New();o.Push(new installer.FileObservation{{Path:"App.exe",Kind:"missing",Size:0,Sha256:""}});o.Push(new installer.FileObservation{{Path:"Data/Readme.txt",Kind:"missing",Size:0,Sha256:""}});return o;}}
@Test
fn ExactManifestSignatureAndPlanGoldens(){{
 const m=candidate();Assert(m.Ok);AssertEq(m.Sha256,"{manifest}");
 const s=installer.PrepareEd25519Transcript(m,"{key.hex()}","{kid}","{signature.hex()}");Assert(s.ShapeOk&&s.VerificationStatus=="unsupported_verifier");AssertEq(s.TranscriptSha256,"{transcript_hash}");AssertEq(s.ManifestSha256,m.Sha256);
 const bad=installer.PrepareEd25519Transcript(m,"{key.hex()}","{'0'*64}","{signature.hex()}");Assert(!bad.ShapeOk&&bad.VerificationStatus=="not_verified");
 const p=installer.PlanInstaller("install",installer.EmptyReceipt(0),m,0,missing(),false);Assert(p.Ok&&!p.ExecutionSupported&&p.DryRun);AssertEq(p.ObservationSha256,"{obs_hash}");AssertEq(p.PlanSha256,"{plan}");
 const out=installer.PlanJson(p);Assert(out.Contains("\\\"executionSupported\\\":false")&&out.Contains("\\\"nextRevision\\\":\\\"1\\\"")&&out.Contains("\\\"action\\\":\\\"WriteNew\\\""));
}}
'''
path=root/'tests/Golden.test.wang'
if '--check' in sys.argv:assert path.read_text()==s,'stale installer golden'
else:path.write_text(s)
print('manifest',manifest,'transcript',transcript_hash,'plan',plan)
