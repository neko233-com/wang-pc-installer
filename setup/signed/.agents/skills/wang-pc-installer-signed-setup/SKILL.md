---
name: wang-pc-installer-signed-setup
description: Read-only dual-signed raw WPCI v1 setup verification and stage-only preview. Never install or activate.
---
Use `CanonicalRawSetupRecipe(candidateCanonical)` for the deliberately restricted exact metadata profile, not a general recipe parser. Supply independently authorized expected canonical manifest digests, anchor digest/revision, active publisher key ID and two Ed25519 signatures (container and target). The container manifest must be one exact raw `Container/Setup.exe` file; candidate is a user Windows x64 AOT manifest with a root executable and sorted paths. VerifyRawSetupStage reads the bounded synthetic/authorized container under existing Fs custody, requires absent independent receipt and all missing observations, and verifies the raw container, raw payload and every raw file against signed declarations. Legacy hex-text checksums are format consistency only. Raw compression 0 only, 16 MiB container/256 KiB windows, ≤128 files. OwnershipVerified, ExecutionSupported, ProtectedCommitSupported always false. No mutation or PE loading/validation, no XPRESS decoding. No implicit fallback, no external archive, use explicit CWANG=0. See README for exact test and limitations.

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `SignedSetup`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
