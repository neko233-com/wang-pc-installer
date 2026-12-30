---
name: wang-pc-installer-trust
description: Verify exact Wang installer manifests with independently provisioned publisher trust policy and actual Ed25519; no apply authority.
---
# Publisher trust
- BuildPublisherTrustPolicy explicit expected product/target/scope/artifact, minimum version, policy revision, raw32 public key and sorted <=64 revoked IDs. Derived SHA256 key ID; canonical bounded policy and exact parser/revalidation. Caller independently provisions trusted policy and expected revision; no arbitrary key from manifest, no durable trust store yet.
- VerifyManifestSignature revalidates exact manifest and policy, audience/floor/revision/claimed key/revocation, domain transcript, then actual Crypto.VerifyEd25519. Verified true only on crypto success, error/status distinguish refusal/unavailable; ExecutionSupported false always. No signing/private key, install, update activation or automatic key rotation.
- Explicit stock0 `wang test tests/TrustedSignature.test.wang --strict -j1` and --wbc, independent public fixture check. Actual VM/WBC2/2 each + Linux amd64 native genuine signature and negative policy/crypto proof. historical Mac/Win native Ed provider missing; new exact Mac arm64 cold stock0 actual verified with core495e8e7f/compiler13d2b4c4, same lock and all cases (fixture audience Win64, host Mac), Mac x64/Win installer trust separate; root CLI shape-only standalone. No external program dependency; optional maintainer OpenSSL verifies public synthetic fixture, private ephemeral key never retained.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

- Exact cold named trust + same-commit installer root at source `922d638647533e0baa2ac96aa297a2954d64e647`: two v3 rows, strict 5/134/28, actual VM valid/negative receipt, unchanged lock `c5f21498b29189edc1eabe40b3c7ec8562887feb0ed14c5ef94be3b0a9c110dd`, six identical curated API entries and deterministic Check. Cold Linux ELF is link-only/distinct from the separately actual direct-source runtime; no installation performed.

- Signed journal APIs: independent provisioned/current protected anchor (not local trust-file authority), exact next revision/audience, monotonic floor/revocation, old key real Ed signature plus new key acceptance on rotation, old revoked. Build/Advance returns proposed next anchor/CAS expected digest and revision cache record, ProtectedCommitSupported=false. Verify <=64/512KiB chain vs independently protected expected final anchor; valid signed fork/truncate/replay denied relative to that anchor, no protection if attacker rolls both back. Stock0 VM/WBC2/2 and actual Mac native private new-only cache435B0600, same-slot fork refusal, same descriptor read, no real protected CAS or installation. See README exact hashes.

- Exact cold journal source66c6a178 two v3 rows, unchanged lock ec704d21, stock0 strict7/238/42 and exact locked API17/16 deterministic; no duplicate native execution. Read `docs/ProtectedAnchorProvider.md` proposed distinct held cache and protected monotonic CAS; not implemented, no Keychain/DPAPI/OS protected store writes, ProtectedCommitSupported=false.

- PrepareGenerationPlan: independently protected expected trust anchor/current receipt digest/revision, real signed user-AOT candidate plus root ownership/no-op guards; changed activation requires signed protected floor exactly release. Immutable exclusive complete stage/verify then protected receipt CAS/stop/restart/retain prior; explicit uninstall no candidate, exact current owned receipt/audience and remove only after known CAS; below-floor deactivation not reactivation. No automatic rollback after CAS. Stock0 VM/WBC2/2 and Mac native same pure cases, DryRun=true both support flags false, no path/process writes.

- StageOnly and crash classification: PrepareGenerationStage actual signed candidate >= current floor but only stage/verify/wait preview; PrepareActivationIntent verifies prior+target signatures and real signed floor transition, exact same generation and target receipt, optional protected inactive receipt. AssessActivationRecovery ONLY relative independently protected intent/observed anchor+receipt hashes: prior/stage, split floor below-old, wrong-order activation, inactive before/after, target/missing stage; never replay or launch, reported stage hash always reverify. Inactive follow-up new revision/generation intent. Actual stock0 VM/WBC new2/2 and affected prior2/2, Mac native pure final. No real stage/protected store/crash injection/install.

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `Trust`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
