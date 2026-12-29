# wang-pc-installer-trust

Separate explicit stock Wang publisher-policy and actual Ed25519 manifest
verification child. Root installer planner/CLI stays shape-only and buildable
on supported Apple/Windows lanes independently of current native Ed provider.
This child verifies **against explicitly provisioned caller policy**, not
against a key supplied by the untrusted package. It does not apply a package,
write trust/rollback state, sign a package, fetch updates or activate WBC/AOT.

- `BuildPublisherTrustPolicy` requires separately provisioned product ID,
  exact target, scope, artifact kind, strict numeric minimum release version,
  positive policy revision, raw 32-byte active Ed25519 public key lowercase hex
  and <=64 sorted unique revoked SHA256 key IDs. Key ID derived from raw public
  key. Canonical UTF-8/ASCII LF `wang-pc-installer-trust/1` policy + SHA256;
  bounded <=8192 bytes. Policy may include active key in revocation set, in
  which case every verification using it refuses. No network trust discovery,
  arbitrary manifest key trust, channel assertion or hidden automatic rotation.
- `ParsePublisherTrustPolicy` accepts only byte-exact canonical shape, checks
  revision/count, exact derived key ID and sorted revocations.
  `IsPublisherTrustPolicyShape` revalidates all scalars/list and hash. Caller
  must provision trustworthy policy and expected revision independently;
  these are not yet a protected durable trust store/monotonic floor.
- `VerifyManifestSignature(manifest,policy,expectedPolicyRevision,claimedKeyId,signatureHex)`:
  revalidate canonical manifest and policy; exact current revision, product/
  target/scope/artifact, version >= trusted floor, exact active key ID and no
  revocation. Bind domain transcript via root `PrepareEd25519Transcript` and
  actual `Crypto.VerifyEd25519(raw32, transcript bytes, raw64)`. `Verified=true`
  only on real positive signature result. Wrong key ID rejects before verify;
  wrong actual signer, valid-shape altered signature or altered exact manifest
  return signature mismatch from crypto, no partial trust. No caller boolean
  used to establish trust. `ExecutionSupported=false` on every result, including
  verified; plan still requires independently authenticated durable history,
  held exact staged files and transactional executor before any application.
- No key generation/signing/private-key API. No native code patch or WBC
  activation. External trust provisioning/revocation/rollback history and
  OS package signing/notarization separate acceptance gates. Numeric minimum
  version is explicit floor, not a persisted cross-process anti-rollback store.

Current exact Wang-mig core42ef2d5a0a879b1f59199368fc54334f3d29a289,
compiler1.0.10 SHA256 `afc6a807544132929773d7fa833d85f7eeda60d5c6c9f2a47e264657f1d12e8b`.
Explicit CWANG=0 actual VM/WBC2/2 each with independent public-only signature
fixture: optional maintainer OpenSSL generated synthetic key in temporary
private directory, signed exact manifest transcript, independently verified;
private key removed, only public key/signature/hashes tracked. No private user
material or signer runtime dependency. Actual Linux amd64 target native probe
(clean PATH/HOME build; child only CWANG=0/PATH empty) PASS valid signature,
modified manifest/signature, wrong actual signer, wrong claimed key, wrong
audience, minimum version, revoked key, stale revision, invalid signature
shape and mutated policy. Exact ELF SHA256
`e5c1aeca1affafb05ed419916af3048ea334a6e623432b43f28413a638c6364b`,
UID65534 cap-drop ALL, Kiri ARM64 Linux host amd64 target execution (no
physical x64 throughput). Strict5/134/28. Manifest SHA256
`be5c09e9036bf11bfb17fc37d7ae0b2471a1cb81dccc71863905ae346722537b`;
transcript SHA256 `b4c16acb7be79e38d583454df25df57c4d82b053a2d8bd539d7f7bf6191d44ca`;
policy SHA256 `aa8769c395b9b22e7ae9a547bfb874e1bff60a3191374b5fefa284ef24e6e04e`.
Linux is development/provider test only, no Linux installer target. Native
Mac/Win64 official Ed provider was not supported by that historical compiler; no
hosted fallback, don't couple root CLI to missing native provider.

    CWANG=0 wang check .
    CWANG=0 wang test tests/TrustedSignature.test.wang --strict -j1
    CWANG=0 wang test tests/TrustedSignature.test.wang --strict --wbc -j1

Use reviewed exact same-repo root+trust installed graph for external consumer;
this direct child test used exact root source snapshot with isolated path adapter.
Optional independent maintainer `python3 -B integration/GenerateSignatureGolden.py --check`
and `--check --verify-openssl` (public-only verification), not default Wang
build/runtime dependency. `--generate-public-fixture` only for a deliberately
new synthetic test key, refuses overwriting existing fixture; no repository
private signing key or user credentials. No actual installation or signature
verification from the root shape-only command.

[中文](README-CN.md) | [English API](docs/api/en/index.html) | [中文 API](docs/api/zh-CN/index.html)

### Exact cold consumer receipt

At public source `922d638647533e0baa2ac96aa297a2954d64e647`, a fresh ordinary
consumer acquired the named `trust` child and the same-repository root at the
same commit (two typed v3 rows). With explicit stock `CWANG=0`, exact compiler
`afc6a807544132929773d7fa833d85f7eeda60d5c6c9f2a47e264657f1d12e8b`,
clean home and Git-only PATH for package custody, strict checked 5 modules,
134 functions and 28 structs; actual cold VM verified the independent valid
signature and rejected the same negative cases. Lock SHA-256
`c5f21498b29189edc1eabe40b3c7ec8562887feb0ed14c5ef94be3b0a9c110dd`
remained unchanged. The cold Linux x64 ELF
`166b7e4325d5448ac5235fa4bfcd9279fcd1c2f681b148dd8151f66d821a1cb0`
was link-only, distinct from the direct-source actual Linux runtime artifact
above. No native cold execution or installation was performed.
The locked child projection passed deterministic `--check`; all six
bilingual public entries exactly match the direct-source inventory (locked
inventory SHA-256 `d0e5af2e25430ef542c9a3664d1fadbe14c3f746d6bd7667994cd70a22317986`).

### Actual stock macOS arm64 trust follow-up

The exact locked source fixture above (root+trust 922d638647533e0baa2ac96aa297a2954d64e647,
unchanged lock `c5f21498b29189edc1eabe40b3c7ec8562887feb0ed14c5ef94be3b0a9c110dd`)
now builds and runs natively on Mac arm64, using compiler-owned official
Ed25519 provider from public Wang core `495e8e7f`, frozen compiler SHA256
`13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4`.
Explicit stock0, strict 5/134/28, clean HOME/Git-only PATH for custody,
no external native compiler/library; Mach-O SHA256
`c24cdba2727eceb9273ebcc5cf2d341447bc5a79ebef81c732f4f94420072b57`.
Actual runtime with empty PATH verified the same independent public
signature and all existing negative crypto/policy cases, ExecutionSupported=false.
This fixture's manifest audience is Windows x64; host is Mac arm64,
not Windows execution or macOS installation. Native macOS x64/Windows
installer trust acceptance separate, no protected trust store mutation,
signing or installer apply.

## Signed trust journal and protected-anchor boundary

`BuildTrustGenesis(provisionedPolicy)` and `ParseTrustAnchor` construct
canonical integrity descriptions only. The caller MUST independently
authorize/protect the provisioned checkpoint and current expected anchor;
a local journal file, caller-created anchor, or candidate manifest does not
supply authority. Genesis domain hash includes exact policy. Anchor includes
revision, canonical policy and digest, chain head and exact canonical SHA256.

`PrepareTrustTransition(priorAnchor,nextPolicy)` validates exact same
product/target/scope/artifact audience, revision+1 (no overflow), monotonic
minimum version and revocation superset. A rotated active key requires
old key revoked in successor and new key not revoked. Old authority signs
domain-separated exact previous anchor hash and next canonical policy; new
authority signs a separate acceptance message binding exact transcript hash
and successor key ID, proving possession. Nonrotation forbids extra new
signature. No signing private key in library. `BuildTrustRecord` and
`AdvanceTrustJournal` actually verify old Ed25519 signature (and new proof
on rotation), exact predecessor hash and canonical record shape. Candidate
head includes previous chain head and complete record SHA; returns exact
expected anchor digest for eventual CAS, proposed next canonical anchor,
record bytes/hash and single-revision filename (only a cache slot, scoped
one product/audience per directory). `ProtectedCommitSupported=false`
always; no persistent protected anchor write, no apply.

`VerifyTrustJournal(provisionedAnchor,records,protectedExpectedFinalAnchor)`
reconstructs <=64 records/512KiB aggregate, <=9000 bytes each, compares the
exact final canonical anchor/digest. Valid signed fork, replay, reordered/
truncated or stale records fail relative to independently expected anchor.
`VerifiedRelativeToProtectedAnchor=true` means exact match to the separately
supplied anchor, **not** proof that storage is protected. A privileged actor
who rolls back both journal and protected anchor can evade local history
checking. No OS secure store/remote monotonic counter/durable CAS, power-loss
commit, root/ancestor identity or multi-file atomic transaction. Do not use
ordinary replace/rename or local file-only anchor as trust authority.

### Exact scoped proof

Independent synthetic old/new Ed25519 keys generated only in optional
maintainer OpenSSL3 private scratch, both private keys deleted. Public
`JournalGolden.json` / deterministic `JournalGolden.wang`; five independent
public signatures verified for raise, rotation (old+new), later, and valid
alternate fork. Exact candidate anchors and transcripts independently derived.
Actual pure stock0 VM/WBC2/2 each, positive exact chain and negative floor,
revocation, revision, audience, active/retired key, wrong old/new signatures,
missing acceptance, replay, individually valid signed fork relative to
expected anchor, truncation, cap and canonical rejection. Root dependency
exact public source at `25d4b50c9270875ccbfa958104f5005a05af05c3` isolated
local adapter; compiler public core495e8e7f SHA256
`13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4`.

Actual native Mac arm64 fixture `JournalStorageProbe.wang`, strict
7 modules/238 functions/42 structs, zero diagnostics, clean HOME/empty PATH
stock0 build/runtime Mach-O SHA256
`82113dbb9818117cf10a3ce8324da924283000c6b26f13c0f26bbf7a22c27985`.
Owned temporary mode0700 directory, one 435-byte new-only cache record mode0600.
Exclusive publish, competing independently signed valid fork same revision
slot refused AlreadyExists and original bytes/hash unchanged. Actual
same-held private descriptor read with owner/mode/ACL/current scope checks and
exact SHA; valid chain/revocation/signature/alternate fork/truncation checks.
Genesis anchor SHA `d9a7b2e09902a5784136e07cbb927f88f0ff529eee17660a038490e9d8465eac`,
record `538073a14faec67b69f733b98eaa4ec26a76b7c995f121e78ebb15c5dd0d3a98`,
expected final anchor `5768d65f7262b4ec471476ff6de10799a8cc7ebb0b2a892a5912d2c2de2ab62b`.
No protected anchor ever persisted; existing new-only file publication
guarantees occupied refusal and complete visible data only, not power-loss
durability, hostile ancestor replacement or protected CAS. Mac private reader
proves same descriptor custody, not all parent permissions or immutable
same-size writes. ProtectedCommitSupported=false; no managed installer.

    CWANG=0 wang test tests/TrustJournal.test.wang --strict -j1
    CWANG=0 wang test tests/TrustJournal.test.wang --strict --wbc -j1

Optional maintainer public signature verification only:
`python3 -B integration/GenerateJournalGolden.py --openssl /explicit/openssl3 --fixture integration/JournalGolden.json --wang-constants integration/JournalGolden.wang`.
Explicit `--new-fixture` only creates new public synthetic test data and
refuses existing paths, never a real signing workflow. Native storage probe
requires own empty private scratch directory; never point at user trust store.

### Exact cold journal source/API

At public source `66c6a178ce31fd5d6ec76a95c458da7b4f0272df`, exact named
trust acquisition selected same-commit root/child, two typed v3 rows,
unchanged lock `ec704d21bca25789cec9a385e6671f3242b52a3bd05f54b97453ba2986f09724`.
Stock0 strict7/238/42 with clean HOME/Git-only PATH, locked API 17/16
curated exact direct entries, deterministic Check. Inventory SHA
`ddab6c82d5d141d2dbf1a37fde33372ddd1bc3c39e96e746748c8d2d13559c4a`.
No cold native/runtime repetition; actual direct-source cache proof above.
ProtectedCommitSupported=false. See [proposed typed protected-anchor/cache
provider design](docs/ProtectedAnchorProvider.md), not an implemented API.

## Signed immutable generation lifecycle dry-run

`PrepareGenerationPlan(operation,priorReceiptCanonical,expectedReceiptSha256,
expectedReceiptRevision,protectedAnchorCanonical,expectedAnchorSha256,
candidateCanonical,keyId,signatureHex,observations)` needs independently
authorized/protected expected anchor and current installed receipt digest/
revision, NOT computed from an untrusted candidate or filesystem cache.
Reparses both exact canonical values; user-scope AOT only. Observation input
is caller-owned dry-run information, not filesystem identity proof.
For install/repair/update the candidate must pass actual current publisher
signature, same audience, revision/floor/revocation policy and root
`PlanInstaller` ownership/conflict/no-op rules. On a changed activation,
the current independently protected minimum version must be **exactly** the
candidate release. A newer signed release whose floor is not yet advanced
returns `advance_protected_floor_first` (publisher must commit a signed
monotonic floor transition separately). Below committed floor denied,
including reinstall after uninstall. No activation predicated on a local
file-only or guessed anchor.

Returns a deterministic dry-run GenerationPlan with exact anchor digest/
policy revision, expected prior receipt digest/revision, actual verification
transcript hash, root plan digest, next canonical receipt/digest and monotonic
receipt revision, deterministic new generation ID `generation-<revision>-<manifestSha>`.
Changed install/repair/update intent is **exclusive complete new generation**
staging and verification, not overwriting live generation paths; any
required stop, protected active receipt CAS, required restart, retain prior
generation. Root per-file plan is only ownership/admission evidence.
No-op returns no steps and unchanged receipt, no stage/CAS.

Explicit uninstall need not verify a newly installable candidate: it accepts
no candidate or signature, uses independently expected prior receipt and
matching policy audience, exact root ownership observations. Thus a previously
installed release below the current floor can be deactivated, not reactivated.
Stop as required, protected active receipt CAS to absent next revision,
remove only exact owned files **after** known commit; preserve user data,
modified/unowned conflict refuses all steps. Already absent is no-op.
Rollback before CAS only discards exact owned staging, active receipt remains
unchanged. After CAS, no implicit older generation activation or automatic
rollback; only separate authorized signed generation transaction consistent
with committed floor. Unknown CAS outcome requires authority reconciliation,
not retry/delete. This is plan intent only: no external process stop/start,
filesystem write, protected CAS, system scope, WBC activation, OS installation
or publisher trust-store mutation. DryRun=true, ExecutionSupported=false,
ProtectedCommitSupported=false always.

Exact independent public synthetic signed release1/release2 and signed floor
transition fixture; no real app/key, private test key deleted. Optional
maintainer OpenSSL3 verified all three signatures and exact receipts.
Stock0 VM/WBC2/2 each: initial install, deterministic repeat/no-op,
repair new immutable generation, update after verified floor transition,
uninstall and absent no-op, explicit deactivation below floor; stale anchor,
wrong receipt digest/revision, uncommitted floor, below-floor reinstall/repair,
wrong signature, owned-content conflict and uninstall candidate refusal.
Exact root snapshot25d4b50 local source adapter, compiler core495e8e7f
SHA `13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4`.
Strict integration7 modules/152 functions/34 structs, zero diagnostics.
Actual stock0 Mac arm64 pure native probe, empty PATH/clean HOME
Mach-O SHA `3e7adb43903fec4b524a98c7fc21e5bbd60e2061f82fbdfa0ddb3daf13a71901`,
all same positive/negative assertions, no actual file/process mutations.

    CWANG=0 wang test tests/GenerationPlan.test.wang --strict -j1
    CWANG=0 wang test tests/GenerationPlan.test.wang --strict --wbc -j1

Optional public-only fixture verification:
`python3 -B integration/GenerateGenerationGolden.py --openssl /explicit/openssl3 --fixture integration/GenerationGolden.json --wang-constants integration/GenerationGolden.wang`.
Explicit --new-fixture only new synthetic keys/files, never replace existing
or use real signing data. See proposed provider design; managed active
receipt and protected anchor CAS remain unimplemented.

Important ordering boundary: do not advance an irreversible floor while an older generation remains runnable without a verified staged candidate and atomic active-receipt transition, or an independently protected recoverable no-active state. This dry-run does not implement that combined authority/recovery. A crash between separate floor advance and active CAS can leave a below-floor active receipt; never infer permission to launch it. Managed apply stays disabled.
