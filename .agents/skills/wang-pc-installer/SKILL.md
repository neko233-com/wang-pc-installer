---
name: wang-pc-installer
description: Build and inspect bounded Windows/macOS installer manifests and pure ownership-aware dry-run plans; distinguish verified execution from planning.
---
# Wang PC installer
- Read README, PLAN and exact generated EN/ZH API. Windows MSI/macOS DMG only, manifest/planner and independently verified bounded DMG package exist; no actual install execution.
- The separate experimental Windows x64 unsigned `setup/` EXE supports explicit `pack` and `inspect`. Install/uninstall fail closed with `OwnershipAuthorityUnavailable`; an unsigned v1 receipt cannot authorize file or registry mutations. Historical native lifecycle code remains dormant, not a current execution guarantee. See `setup/README.md`; root manifest/planner/trust semantics are unchanged.
- `BuildUserManifest` defaults user; explicit `BuildManifest` scope system is not privilege. `ParseCanonicalManifest` and `IsManifestShape` check exact canonical shape, `CompareVersions` returns -2 invalid; `MatchSmallPayload` verifies actual bytes ≤1MiB, no streaming file claim.
- `PrepareEd25519Transcript`: trusted expected public key raw32 hex, keyId SHA256 raw key, signature raw64 hex, exact domain transcript. ShapeOk never verification, current unsupported_verifier. No caller trust bool or fallback. Never apply until real trusted signature/receipt/provider exists.
- `PlanInstaller` install/repair/update/uninstall uses exact receipt revision plus complete old/new observation set. No adoption of unowned file, no deletion of modified data, no scan/path side effects. Conflict blocks whole plan. Conditional rollback action requires held prior generation and future durable executor; not actual recovery. `PlanJson` informational exact int64 decimal strings; DryRun=true and ExecutionSupported=false. AOT stop/restart metadata, WBC ABI/schema equality not actual activation.
- Reproduce explicit `CWANG=0 wang check .`, affected Planner.test and Golden.test VM/WBC; optional independent Python golden and JSON probe, not runtime dependency. Exact scoped6/6 each and stock Linux amd64 target pure native actual, no Windows/macOS installer behavior signed off. No actual user file or package writes.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

- Read-only CLI `src/Main.wang` (library entry unchanged), mandatory explicit `--dry-run`, no --apply. Manifest/receipt/observations input via bounded held regular nofollow reader, strict canonical text; caller observation not filesystem proof. `ParseReceiptText`/`ReceiptPreviewText`/`ParseObservationText`, exact decimal revision. JSON/status0 plan only, 2 usage, 3 refusal/conflict, 4 unavailable verifier/apply. `signature` shape success still4. Optional sibling scripts CMD/PS1/sh; no mandatory shell. Actual VM19/19 + native Linux amd64 guest20/20 incl sh path with spaces, all synthetic inputs unchanged, Win link-only and static wrappers, Mac stock fixed slot capacity gap. MSI child `msi/` separate evidence; no install lifecycle.
- All ASCII-case-equivalent directory prefixes must retain exact spelling across manifest and old/new union; reject aliases (Data/A vs data/B), not just duplicate filenames. Current affected pure8/8 VM/WBC each, CLI VM19/19.
- Mac full read-only CLI current scalable Apple stock core48099702/CLI4cbf3d6f actual20/20, source e56a8b5, no install. DMG child actual pure APM raw UDIF writer + OS verify and readonly mount/detach, historical raw HFS fixture maintainer-only. New pure bounded HFSX v5/APM from explicit entries, actual native stock0 plus independent fsck/readonly mount exact app bytes/modes and detach. No managed install or broad filesystem yet. See `dmg/README.md`.
- `trust/` optional separate child actual verified explicit publisher trust in stock0 VM/WBC/Linux amd64 target and actual Mac arm64 cold verifier (core495e8e7f). Root PrepareEd25519Transcript and signature CLI remain shape-only, no apply; Mac x64/Win installer trust acceptance separate. Use trust child exact policy, never pass an arbitrary verified boolean.

- Optional `dmg/signed/` combines exact independently provisioned root/dmg/trust dependencies, true Ed verification, canonical plist and arm64 AOT structure. Actual synthetic native package, signed hash-correct conflicting negatives and read-only mount/detach. No installation or execution.

- Trust signed journal verifies exact predecessor, revision/floor and rotation old/new proofs, revocation superset, replay/fork/truncation relative independently protected anchor. Actual Mac stock0 new-only private cache, not protected store. ProtectedCommitSupported=false.

- Signed generation dry-run inside trust: actual candidate signature, independently protected expected receipt/anchor, current floor exactly release for changed activation, immutable complete stage/verify/protected active CAS intent, exact ownership uninstall, no implicit rollback. No actual execution or protected CAS; require combined authority/recoverable inactive state before floor advance could leave old below-floor active receipt.

- StageOnly verifies current signed candidate before irreversible floor, PrepareActivationIntent rechecks prior/target signatures and exact proposal, AssessActivationRecovery pure independently protected state classification, explicit inactive new intent, never replay/launch; physical stage always reverify. No actual protected store/commit.

- Separate marker-only signed DMG maintainer developer launch exact known synthetic hashes, readonly mount/verify/copy/detach then direct benign marker once, actual exit0/cleanup. No arbitrary app, registration or managed install. Explicit authorization required.

- Optional trust/cli signed Agent preview (stage/generation/intent/recovery) strict bounded canonical inputs and independently expected hashes/revision, mandatory dry-run JSON/exit, all physical/authority/actions/launch flags false. Actual Mac stock0 external38/38 no writes, optional sh/PS1/CMD. Root shape-only remains.

- Optional `setup/signed/`: dual independently provisioned publisher-signed raw WPCI v1 container/target verification and StageOnly dry-run; 16 MiB/256 KiB windows, uncompressed only, no ownership or execution authority. Read `setup/signed/.agents/skills/wang-pc-installer-signed-setup/SKILL.md`.

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `Installer`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
