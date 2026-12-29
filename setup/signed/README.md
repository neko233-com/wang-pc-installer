# Signed raw setup preview

A separate opt-in **read-only** WPCI v1 profile. The experimental parent setup
EXE still refuses installation/uninstallation. This library does not load,
execute, author, publish or modify an EXE, write a registry key or activate a
generation. It is not MSI, Authenticode or a protected installation executor.

## API

- `CanonicalRawSetupRecipe(candidateCanonical)`: deterministic minimal exact
  metadata for a valid user Windows x64 AOT manifest, root entry path, maximum
  128 files. Product ID is used as name, publisher, installation/shortcut
  identity and registry namespace metadata; no legacy keys or arbitrary
  registry values. The metadata is a canonical byte comparison, not a general
  parser or registry authorization. Return empty on unsupported scope.
- `VerifyRawSetupStage(path, containerCanonical, expectedContainerManifestSha256,
  containerSignature, candidateCanonical, expectedCandidateManifestSha256,
  candidateSignature, anchorCanonical, expectedAnchorSha256, expectedRevision,
  keyId, receiptCanonical, expectedReceiptSha256, expectedReceiptRevision,
  observations)` returns a `SetupCheck`. Independently provision exact anchor,
  both manifest digests, and prior receipt digest/revision; never trust these
  merely because the container supplied them. Both canonical manifests must
  verify under the same active Ed25519 publisher/audience/floor. Container
  manifest is specifically one `Container/Setup.exe` raw file; target manifest
  is separate, exact product/version and intended files. Path is a caller
  authorized existing file under current Fs grants, not taken from metadata.

Only an absent independently supplied receipt and missing file observations
can prepare a `trust.PrepareGenerationStage("install", ...)` plan. No observed
ownership is certified; this is an unexecuted stage intent. All results have
`OwnershipVerified=false`, `ExecutionSupported=false`,
`ProtectedCommitSupported=false`. Even a successful result does **not**
authorize launch, write or registry changes. `WholePayloadVerified` becomes
true only after all digest and extent checks.

## Exact stream contract

Raw WPCI v1 only, ≤16 MiB full container, ≤256 KiB binary read windows and
≤128 files; hex checksum input ≤512 KiB per window. No whole payload buffering,
decompression or XPRESS. A held file reader streams stub, metadata, exact
ordered table, raw bodies and the repeated footer in order. Exact full raw
container SHA-256 is compared to the signed container manifest; each file's
raw SHA-256 and raw size are compared to the signed candidate; the legacy
file/footer hashes of lowercase hexadecimal **text** are separately checked
only for v1 format consistency. Payload SHA-256 in the receipt is raw bytes.
Each table path, count, sizes and exact canonical metadata match the candidate.
Extra data, missing windows, unknown compression, inconsistent footer and
changed observed bytes fail closed. Reader size checked before/after, all hash
contexts and reader closed on completion/refusal. No snapshot or future path
identity guarantee under concurrent mutation; any future staged write must
reverify exact bytes and protected custody. No PE architecture/loadability
inspection is claimed, and no user files are touched by the probe.

## Tests / evidence

Source exact compiler Wang 1.0.10 SHA256
`b0b70e536c15cfb93a9718e68f0fd65470ee0edc696f9b744ae5f0246e9d0c5e`.
Isolated exact public parent `3e29c9c28929eecce95e916c48545552aedaaae6`
root+trust source path dependencies (not a cold Git package claim). Strict
7 modules/305 functions/53 structs; source ownership OK. Pure preflight VM
1/1 and WBC 1/1. Full tiny synthetic read-only twelve-mode probe VM/native
12/12 and WBC test 1/1 executing the same twelve modes; final Mac arm64 probe
SHA `7e862dfce45037823ee89b4969f8a6b0704c54e9e7557b2a806b95956ccc64fc`.
Independently signed fixtures use a temporary test key (deleted; public key
and signatures only). The actual synthetic container is 270,858 B, including
one 270,000 B file crossing a window and one empty file. Stub and entry are
synthetic markers, not loadable executables. Full container SHA
`a23edc3247b927e65dd49ad1042b7cee76f7a89ef067086472ae763e400adeb7`,
raw payload SHA `c3b8290827c9cb2464d8bfed33653417787cb580202ae7f10b2f556640542c44`,
stage plan SHA `d6b7e253920925c6122366aacd9dbbb2f1ca878a994965b77e9d5fdc5c5653b5`.
Actual signed mismatched metadata/table, legacy checksum, compression, target
raw digest, stale revision, occupied observation, version floor, both wrong
signatures and same-size tampered stub rejected. Exact parent Format.wang
ParseRecipe/MetaText was cross-checked against canonical metadata in a separate
isolated probe (not copied into the child). Fixture recreation byte-identical
with the independent signed golden bytes. No Windows execution, actual app,
installation or protected commit claim.

Default affected validation: `CWANG=0 wang test tests/Preflight.test.wang --strict`
and `--wbc`. Optional maintainer-only independent fixture preparation (Python,
not a production/default requirement): run
`python3 integration/PrepareRawFixtures.py fixtures` in an owned scratch package
copy; destination must not exist. Then
`CWANG=0 wang run integration/Verify.wang -- fixtures`,
`CWANG=0 wang test integration/ReadOnlyGate.wang --strict --wbc` and optional
stock native build of that benign verifier. Never execute generated fixture
containers. Do not check generated files into source. The pure verifier requires
no Go/Python/OpenSSL/user toolchain; explicit external Git for source custody
is permitted.

### Exact cold package proof

Public source `c7b7dcd9766fe8191f7b5af459b2c6a0845bfd63` acquired by explicit
named commit for all three v3 rows: installer root, trust and setup/signed.
Fresh independent HOME and WANG_HOME/cache, Git-only PATH for source custody,
explicit CWANG=0. Checked ownership clean 10 modules/309 functions/53 structs;
installed ordinary consumer VM performed the exact same twelve-mode read-only
probe with identical container/payload/StageOnly digests. Lock before/after
unchanged SHA256 `2ad4cd210dc5b57818ea1b933aca7373371b1a21a78553dbb4fdbd5c772e0d52`.
This is actual cold source/VM use, not a second native run or production
installer. No setup EXE executed and no real application or user data modified.
