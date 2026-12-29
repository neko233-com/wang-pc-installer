# wang-pc-installer

Pure Wang installer tooling for Windows x64 (MSI) and macOS arm64/x64
(DMG). This first release is **manifest, hashing and dry-run planning only**.
No MSI or DMG artifacts are generated yet; no system installation, registry,
privilege elevation, file deletion, automatic update or executable patching.
Linux is a development/test target only, not an installer product target.

## First implemented scope

- `BuildUserManifest` defaults to per-user. `BuildManifest` accepts explicit
  `system` scope (a planning choice, not authority or privilege). Product ID
  lowercase dotted ASCII, numeric `major.minor.patch` only, Windows x64/macOS
  arm64/x64, artifact `AOT` or `WBC`. AOT Windows entry `.exe`; macOS entry
  `Name.app/Contents/MacOS/Executable`. WBC requires exact runtime ABI and
  schema SHA256 plus `.wbc` entry; this does not prove bytecode compatibility.
- Canonical `wang-pc-installer-manifest/1` UTF-8/ASCII text, LF, exact sorted
  case-insensitive path list, decimal byte counts and lowercase SHA256. Max
  512 files, 1 TiB logical total, 196608-byte manifest; no large allocations.
  Portable ASCII relative paths only, 240 bytes / 24 segments / 64 bytes per
  segment, no traversal, absolute paths, ADS, backslashes, reserved Windows
  names, trailing dot/space, hidden path prefix, duplicates or file/ancestor
  collisions. `ParseCanonicalManifest` accepts only exact reserialized bytes;
  `IsManifestShape` revalidates a possibly mutable list. `MatchSmallPayload`
  checks actual bytes and SHA256 up to 1 MiB in memory, not a file reader or
  streaming verification provider.
- `PrepareEd25519Transcript` pins algorithm, raw 32-byte public key (lowercase
  hex), key ID SHA256 of raw key, and raw 64-byte signature (lowercase hex).
  Transcript is `wang-pc-installer-signature/1\ned25519\n<keyId>\n` followed
  by exact canonical manifest bytes. ShapeOk is **not signature verification**;
  status is `unsupported_verifier` even for valid shape. No caller boolean,
  hash-as-signature or HMAC substitution. No apply when verifier unavailable.
  Future official stock verifier must use a trusted separately provisioned
  public key/audience, version/rollback/revocation policy and real signature
  verification; no private keys in manifest, logs, or fixture.
- `PlanInstaller` takes explicit `install`, `repair`, `update`, or `uninstall`,
  caller-observed installed receipt revision and exact path state (file/missing/
  other). `EmptyReceipt` is initial or tombstone input; no durable receipt yet.
  Checks exact product/target/scope/kind, expected revision, strictly newer
  changed release, WBC ABI/schema equality, case-only moves and path-shape
  changes refused. Same installed manifest may be requested again idempotently.
- Actions `Keep`, `WriteNew`, `ReplaceOwned`, `RemoveOwned`, `AlreadyAbsent`,
  `Conflict`; new path is never adopted merely by matching bytes. Existing
  modified/unowned/redirected path conflicts; all actions blocked if any
  conflict. Caller observations must exactly cover the old/new union, not
  unrelated user files; uninstallation only proposes exact owned removals.
  No implicit scan, filesystem access, symlink traversal, deletion or retry.
- Conditional rollback intent: `RemoveNewIfExact`, `RestorePriorIfExact`,
  `RestoreMissingPrior`, `None`, `Blocked`. Future executor needs a held
  immutable previous generation, independently verified staged new content,
  no-overwrite publication and a durable journal; these are **conditions**, not
  current rollback execution or a two-file atomic transaction claim.
- `PlanJson` gives structured dry-run JSON, exact decimal strings for int64
  revision/byte sizes, prior/candidate/observation/plan SHA256, stop/restart
  and action counts/details. All plans have `DryRun=true` and
  `ExecutionSupported=false`. `Ok` means plan admissibility only; JSON and
  caller observations are not a trusted filesystem receipt or authorization.
  AOT updates require stop/restart for a changed existing generation;
  uninstall stop only. WBC metadata equality is not activation proof; no
  loaded native executable patch or automatic hot update.

## Reproduce the bounded pure gate

    CWANG=0 wang check .
    CWANG=0 wang test tests/Planner.test.wang --strict -j1
    CWANG=0 wang test tests/Planner.test.wang --strict --wbc -j1
    CWANG=0 wang test tests/Golden.test.wang --strict -j1
    CWANG=0 wang test tests/Golden.test.wang --strict --wbc -j1
    CWANG=0 wang run integration/Probe.wang

Optional independent developer fixture only: `python3 -B integration/GenerateGolden.py --check`
and pipe actual probe output to `python3 -B integration/VerifyProbe.py`. Python
is not a Wang application build/runtime dependency. Current exact stock compiler
1.0.10 SHA256 `2d636f80a6e14828cda58fc3a7c2a3969fafdee011d8b35389d59b47abb70acf`;
VM/WBC pure 6/6 each, independent actual JSON VM and stock Linux amd64 native
probe pass. Linux ELF SHA256 `19a55ac2ab8900b3d46c0e301ec9033d84d170cb61362df1796ac4746ad40017`,
clean HOME and empty PATH build, actual guest child `CWANG=0 PATH=` on Kiri
ARM64 host (amd64 target execution, not physical performance or an installer).
No external provider/CC, no actual Windows/macOS install or OS package generation.

## Product lifecycle (planned, not implemented)

Windows: actual MSI database/embedded CAB with disposable ProductCode and
UpgradeCode, standard-user LocalAppData default, explicit system privilege,
install/repair/major upgrade/downgrade refusal/uninstall that preserves user
data. Use Windows Installer OS semantics, not ZIP renamed MSI or WiX. Raw
OS result (e.g. restart required) must be preserved in JSON, no automatic
reboot. macOS: genuine mountable UDIF DMG housing app bundle; managed copy,
receipt and repair/uninstall/update distinct from the container; signature,
notarization and stapling are separate platform gates. No App Store workflow.
Both: one executable with explicit human and unattended Agent command modes,
JSON/status/exit codes, optional CMD/PowerShell/sh wrappers, exact dry-run
approval, signing and rollback/fault injection. No live user migration.

[中文](README-CN.md) | [English API](docs/api/en/index.html) | [中文 API](docs/api/zh-CN/index.html) | [Plan](PLAN.md)
