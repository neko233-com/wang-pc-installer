#!/usr/bin/env python3
"""Independent publisher fixture; explicit creation uses disposable OpenSSL key.
Only public key/signature/manifest hashes are tracked. No private key retained.
"""
import pathlib,sys,hashlib,json,tempfile,subprocess
root=pathlib.Path(__file__).resolve().parent.parent;fixture=root/'integration/SignatureFixture.json'
A='a'*64;B='b'*64;C='c'*64
canonical='wang-pc-installer-manifest/1\ncom.example.fixture\n1.0.0\nwindows-x64\nuser\nAOT\nApp.exe\n\n\n2\nApp.exe\t4\t'+A+'\nData/Readme.txt\t0\t'+B+'\n'
sha=lambda b:hashlib.sha256(b).hexdigest()
def transcript(k):return ('wang-pc-installer-signature/1\ned25519\n'+k+'\n'+canonical).encode()
if '--generate-public-fixture' in sys.argv:
 assert not fixture.exists(),'refuse replacing public fixture'
 with tempfile.TemporaryDirectory(prefix='wang-synthetic-ed-fixture-') as d:
  p=pathlib.Path(d);key=p/'synthetic-private.pem';pub=p/'pub.der';msg=p/'message';sig=p/'signature'
  subprocess.run(['openssl','genpkey','-algorithm','ED25519','-out',str(key)],check=True,capture_output=True,timeout=10)
  subprocess.run(['openssl','pkey','-in',str(key),'-pubout','-outform','DER','-out',str(pub)],check=True,capture_output=True,timeout=10)
  der=pub.read_bytes();assert der[:12]==bytes.fromhex('302a300506032b6570032100') and len(der)==44;raw=der[12:];kid=sha(raw);msg.write_bytes(transcript(kid));subprocess.run(['openssl','pkeyutl','-sign','-rawin','-inkey',str(key),'-in',str(msg),'-out',str(sig)],check=True,capture_output=True,timeout=10);signature=sig.read_bytes();assert len(signature)==64
  subprocess.run(['openssl','pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',str(pub),'-in',str(msg),'-sigfile',str(sig)],check=True,capture_output=True,timeout=10)
  fixture.write_text(json.dumps({'kind':'synthetic-public-ed25519-signature/1','publicKeyHex':raw.hex(),'keyId':kid,'signatureHex':signature.hex(),'manifestSha256':sha(canonical.encode()),'transcriptSha256':sha(transcript(kid))},indent=2)+'\n')
obj=json.loads(fixture.read_text());key=obj['publicKeyHex'];kid=obj['keyId'];sig=obj['signatureHex'];assert len(bytes.fromhex(key))==32 and sha(bytes.fromhex(key))==kid and len(bytes.fromhex(sig))==64 and obj['manifestSha256']==sha(canonical.encode()) and obj['transcriptSha256']==sha(transcript(kid))
if '--verify-openssl' in sys.argv:
 with tempfile.TemporaryDirectory(prefix='wang-public-ed-verify-') as d:
  p=pathlib.Path(d);(p/'pub.der').write_bytes(bytes.fromhex('302a300506032b6570032100'+key));(p/'message').write_bytes(transcript(kid));(p/'sig').write_bytes(bytes.fromhex(sig));subprocess.run(['openssl','pkeyutl','-verify','-rawin','-pubin','-keyform','DER','-inkey',str(p/'pub.der'),'-in',str(p/'message'),'-sigfile',str(p/'sig')],check=True,capture_output=True,timeout=10)
wrong='d75a980182b10ab7d54bfed3c964073a0ee172f3daa62325af021a68f707511a';assert wrong!=key;wrongkid=sha(bytes.fromhex(wrong));changed=bytes([bytes.fromhex(sig)[0]^1])+bytes.fromhex(sig)[1:]
policy='wang-pc-installer-trust/1\ncom.example.fixture\nwindows-x64\nuser\nAOT\n1.0.0\n7\n'+key+'\n'+kid+'\n0\n';policysha=sha(policy.encode())
common=f'''// Generated public-only independent Ed25519 fixture.
import installer;
import "../src/Lib.wang" as trust;
const Key:string="{key}";const KeyId:string="{kid}";const Signature:string="{sig}";
const BadSignature:string="{changed.hex()}";const WrongKey:string="{wrong}";const WrongKeyId:string="{wrongkid}";
fn manifest(digest:string)->installer.Manifest{{const files:List<installer.PackageFile> = List.New();files.Push(new installer.PackageFile{{Path:"App.exe",Size:4,Sha256:digest}});files.Push(new installer.PackageFile{{Path:"Data/Readme.txt",Size:0,Sha256:"{B}"}});return installer.BuildUserManifest("com.example.fixture","1.0.0","windows-x64","AOT","App.exe","","",files);}}
fn policy(key:string,floor:string,target:string,revoked:List<string>)->trust.PublisherTrustPolicy{{return trust.BuildPublisherTrustPolicy("com.example.fixture",target,"user","AOT",floor,7,key,revoked);}}
fn empty()->List<string>{{return List.New();}}
fn exactPositive(){{const m=manifest("{A}");const p=policy(Key,"1.0.0","windows-x64",empty());Assert(m.Ok&&p.Ok);AssertEq(m.Sha256,"{obj['manifestSha256']}");AssertEq(p.Sha256,"{policysha}");const parsed=trust.ParsePublisherTrustPolicy(p.Canonical);Assert(parsed.Ok&&parsed.Sha256==p.Sha256);const v=trust.VerifyManifestSignature(m,p,7,KeyId,Signature);Assert(v.Verified&&v.Status=="verified"&&!v.ExecutionSupported);AssertEq(v.TranscriptSha256,"{obj['transcriptSha256']}");AssertEq(v.PolicySha256,p.Sha256);}}
fn exactNegative(){{const m=manifest("{A}");const p=policy(Key,"1.0.0","windows-x64",empty());
 const tamper=trust.VerifyManifestSignature(m,p,7,KeyId,BadSignature);Assert(!tamper.Verified&&tamper.Error=="signature_mismatch"&&!tamper.ExecutionSupported);
 const modified=trust.VerifyManifestSignature(manifest("{C}"),p,7,KeyId,Signature);Assert(!modified.Verified&&modified.Error=="signature_mismatch");
 const wrongIssuer=trust.VerifyManifestSignature(m,policy(WrongKey,"1.0.0","windows-x64",empty()),7,WrongKeyId,Signature);Assert(!wrongIssuer.Verified&&wrongIssuer.Error=="signature_mismatch");
 const claimed=trust.VerifyManifestSignature(m,p,7,WrongKeyId,Signature);Assert(!claimed.Verified&&claimed.Error=="wrong_signer");
 const wrongAudience=trust.VerifyManifestSignature(m,policy(Key,"1.0.0","macos-arm64",empty()),7,KeyId,Signature);Assert(!wrongAudience.Verified&&wrongAudience.Error=="wrong_audience");
 const below=trust.VerifyManifestSignature(m,policy(Key,"2.0.0","windows-x64",empty()),7,KeyId,Signature);Assert(!below.Verified&&below.Error=="version_below_floor");
 const revoked:List<string> = List.New();revoked.Push(KeyId);const revokedResult=trust.VerifyManifestSignature(m,policy(Key,"1.0.0","windows-x64",revoked),7,KeyId,Signature);Assert(!revokedResult.Verified&&revokedResult.Error=="revoked_key");
 const stale=trust.VerifyManifestSignature(m,p,6,KeyId,Signature);Assert(!stale.Verified&&stale.Error=="stale_policy_revision");
 const short=trust.VerifyManifestSignature(m,p,7,KeyId,"00");Assert(!short.Verified&&short.Error=="invalid_signature_shape");
 Assert(!trust.ParsePublisherTrustPolicy(p.Canonical.Replace("\\n7\\n","\\n07\\n")).Ok);
 const mutable=policy(Key,"1.0.0","windows-x64",empty());mutable.RevokedKeyIds.Push(KeyId);const forged=trust.VerifyManifestSignature(m,mutable,7,KeyId,Signature);Assert(!forged.Verified&&forged.Error=="invalid_policy_shape");
}}
'''
tests=common+'@Test\nfn ActualPublisherSignature(){exactPositive();}\n@Test\nfn PublisherPolicyAndSignatureRefusals(){exactNegative();}\n'
probe=common+'fn main(){exactPositive();exactNegative();Io.Println("verified '+obj['manifestSha256']+' '+obj['transcriptSha256']+' '+policysha+'; tamper/wrong signer/audience/floor/revoked/stale refused; executionSupported=false");}\n'
for dest,text in [(root/'tests/TrustedSignature.test.wang',tests),(root/'integration/Probe.wang',probe)]:
 if '--check' in sys.argv:assert dest.read_text()==text,'stale public signature golden'
 else:dest.write_text(text)
print('manifest',obj['manifestSha256'],'transcript',obj['transcriptSha256'],'policy',policysha,'keyId',kid)
