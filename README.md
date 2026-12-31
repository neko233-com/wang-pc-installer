# wang-pc-installer

See [stock WPCI](setup/README.md) for the current pure Wang raw packer and independent readback. Earlier XPRESS receipts apply only to older sources. No actual installation.

Pure Wang installer tooling for Windows x64 (MSI) and macOS arm64/x64
(DMG). This first release is **manifest, hashing and dry-run planning only**.
No MSI or DMG artifacts are generated yet; no system installation, registry,
privilege elevation, file deletion, automatic update or executable patching.
Linux is a development/test target only, not an installer product target.

The separate experimental Windows x64 unsigned EXE format is in
[setup/README.md](setup/README.md). It can pack and inspect the raw container;
install/uninstall currently fail closed with `OwnershipAuthorityUnavailable`.
The historical HKCU/shortcut/ARP implementation remains dormant until independently
verified file and registry custody and transactional lifecycle are available.
The root library remains planning-only.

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

## Read-only Agent CLI and optional launchers

Build the standalone entry with stock compiler only (library entry remains
`src/Lib.wang`):

    CWANG=0 wang build-bin src/Main.wang --no-plugins -o build/installer

Current target scope: Linux amd64 **development proof only**, Win64 link-only.
The previous macOS arm64 full CLI fixed slot failure was resolved in the
public scalable Apple stock compiler (exact receipt below). Do not silently
use a hosted toolchain. The actual native install actions are
not implemented. Execute the binary from the authorized working directory of
explicit input files (existing filesystem grants; no new grant or root change).

    wang-pc-installer manifest --manifest "inputs/Manifest.txt"
    wang-pc-installer install --dry-run --candidate "inputs/Manifest.txt" --observations "inputs/Observations.txt" --absent-revision 0 --expected-revision 0
    wang-pc-installer repair --dry-run --candidate "inputs/Manifest.txt" --observations "inputs/Observations.txt" --receipt "inputs/Receipt.txt" --expected-revision 1
    wang-pc-installer update --dry-run --candidate "inputs/Next.txt" --observations "inputs/Observations.txt" --receipt "inputs/Receipt.txt" --expected-revision 1
    wang-pc-installer uninstall --dry-run --observations "inputs/Observations.txt" --receipt "inputs/Receipt.txt" --expected-revision 1
    wang-pc-installer signature --manifest "inputs/Manifest.txt" --public-key-hex KEY --key-id SHA256 --signature-hex SIGNATURE

JSON output by default except `help`; no installation flags accepted without
explicit `--dry-run`. Exit0 means *read-only check or admissible plan*, never
installed; 2 invalid command/options, 3 input/shape/observation/conflict or
stale state, 4 actual apply/verifier unavailable. `signature` valid envelope
shape still returns 4 and `verificationStatus=unsupported_verifier`. System
scope additionally needs `--allow-system` for planning only, not elevation.
Inputs held regular-file checked no-follow readers, bounded length (manifest
196608 bytes, receipt +128, observations 512KiB), pre/post size, no writes,
strict UTF-8 and exact canonical parse; same-size external mutation not a
snapshot guarantee. No implicit path discovery or actual installed observation.
Receipt preview text: `wang-pc-installer-receipt/1` LF, decimal revision LF,
`present` LF then canonical manifest, or `absent` LF (no body). Caller data,
not authenticated or durably published. Observations: `wang-pc-installer-observations/1`
LF followed by case-insensitive sorted unique rows `path<TAB>file|missing|other<TAB>decimal-size<TAB>sha256<LF>`;
missing/other require size0 and empty digest. Exact old/new union only.
Optional sibling launchers under `scripts/`: sh, CMD, PowerShell. No mandatory
shell if using binary; Windows wrappers syntax/static only, native execution
not verified. Shell path with spaces tested in actual Linux guest, no privilege.

Current exact compiler2d636f80 above, pure Planner6 + Golden1 VM/WBC each7/7,
strict CLI5/213/36. Independent actual CLI VM19/19, stock Linux amd64 target
20/20 second fixture with read-only sibling launcher and binary paths containing
spaces. First wrapper fixture hit guest /tmp noexec (corrected without changing
permissions); noexec remained, ordinary UID65534/cap-drop ALL, 8MiB disposable
input tmpfs, every input byte hash unchanged. Exact Linux ELF SHA256
`f7162e1ee2e6ad651a3623b284dd1f0f480ed19b552387e093b9bc5e70c94bef`; Win64 PE
link-only SHA256 `51ab85dc196d44b7bc71116af5e689a9a713520446cb1f9f1c43d8881b209646`.
No actual Windows/macOS installer or Windows CLI execution. Optional independent
`CWANG=0 python3 -B integration/RunCliGate.py --wang <compiler>`; native fixture
requires exact `--binary <reviewed executable>` and optional `--wrapper <sibling
sh launcher>`; not an application build/runtime dependency.

[MSI child](msi/README.md): separately verified pure bounded CAB/typed table
plan and actual separate Win64 Windows Installer COM database authoring/readback fixture (source4323b7a35444f1b272ed49db5f5ceb4bcfe18ba8, receipt be0c7a80c6b828f0b56147c878c972fcf00e5fc4). Actual OS installation lifecycle still pending; see child exact evidence, not an MSI suffix trick.

Path custody hardening: distinct final paths sharing a differently cased
directory prefix (e.g. Data/A vs data/B) are now rejected in the manifest and
old/new union, even if each release alone is valid. No silent host normalization.
Current affected pure VM/WBC each8/8 incl new negative and prior valid spelling;
CLI VM19/19. Native CLI20/20 above refers to prior exact stage, no new native
execution claim for this pure path guard.

Mac full CLI follow-up: exact root e56a8b5 with scalable Apple public compiler
source48099702719ca67bac8ef03a930394c619a7e529, CLI SHA256
`4cbf3d6fc4c6be2be0097baa5301ec66750ab8fe5ea922af9f2a20d4e21d5295`, stock0
clean HOME/PATH build and actual macOS arm64 read-only CLI 20/20, including sh
sibling path with spaces, input bytes unchanged. Mach-O SHA256
`d25a7b4ef4b7c1481c836e479340cdbf5efdc096da6bc7a2265042a862d5629f`.
Prior fixed slot gap closed for this CLI, not actual installation.

[DMG child](dmg/README.md): genuine pure Wang bounded APM raw UDIF authoring,
actual stock0 macOS writer, native OS full CRC verify and readonly mount of
own synthetic .app bytes/mode, exact detach; optional maintainer raw HFS input
fixture only in the historical scope. New pure HFSX v5/APM profile authors
a 2MiB filesystem from <=32 explicit entries and <=1MiB data without an OS
filesystem generator; actual stock0 Mac native, independent read-only fsck
and mount verified four exact files/modes including empty and detached.
No app execution. Managed install and broader filesystem remain pending.

[Publisher trust child](trust/README.md): actual explicit externally provisioned Ed25519 policy and real verification, stock0 VM/WBC, Linux amd64 target and actual Mac arm64 cold positive/negative proof (native Mac x64/Windows installer trust acceptance separate). Root shape-only CLI remains no verification/apply. No trust store or transaction mutation.

[Signed DMG optional child](dmg/signed/README.md): independently provisioned Ed25519 publisher policy and canonical macOS arm64 bundle identity, actual native stock0 signed-manifest package and read-only mount of a synthetic AOT executable. No app execution, OS signing or managed installation.

Trust journal follow-up in trust child: independently provisioned anchor, actual signed monotonic policy revision/floor/rotation, replay/fork/truncation checks relative independently protected expected anchor, actual Mac new-only private cache record and collision/readback. ProtectedCommitSupported=false: no durable protected anchor/CAS or managed execution.

Signed generation dry-run in trust child uses actual candidate verification and independently expected receipt/anchor, immutable exclusive complete stage/verify/protected activation CAS intent and explicit deactivation/ownership guard. Changed activation requires signed protected floor exactly release; no implicit rollback after CAS, no actual protected commit. A safe combined activation authority or protected recoverable inactive state must prevent below-floor old generation startup across floor/CAS interruption.

StageOnly and activation recovery in trust child: verify signed candidate for exclusive staging before floor, same candidate under signed target authority, canonical combined CAS intent and explicit protected no-active alternative. Pure recovery distinguishes prior/staged/split-floor/split-activation/inactive/target, below-floor receipt and unknown state, requires physical stage recheck, never replay/launch. Actual native pure tests, no real protected authority or filesystem mutation.

Separate explicitly approved exact signed synthetic developer fixture: reverified public signature and readonly mounted payloads, copied only exact declared files to owned temp, detached and directly executed benign marker once (exit0 exact stdout/empty stderr, cleanup). No LaunchServices, registration, OS signing or managed install; not a general launch API.

[Agent preview optional CLI](trust/cli/README.md): actual signed stage/generation/intent/recovery JSON command previews, strict named arguments and independent expected digests/revision, mandatory dry-run, explicit false authority/physical/action/launch flags. Actual stock0 Mac native external38/38 exact unchanged inputs, optional sibling sh/PS1/CMD wrappers (Mac sh actual2/2), no managed install or protected CAS. Root shape-only CLI unchanged.

The [DMG streaming recipe](dmg/README.md#realistic-bounded-gui-distribution-recipe-plan-only) supports realistic declared GUI size (fixed 16MiB HFSX, <=12MiB payload, 256KiB windows). The [signed stream child](dmg/signed/README.md#actual-full-signed-gui-artifact-stream-ordinary-mac-new-only-publication) now actually verifies all payload/raw/image SHA and publishes one ordinary cooperating Mac new-only 16,814,167-byte image containing the pinned font/OFL and synthetic AOT app. Independent checksum/readonly mount, exact payload modes and detach passed. No managed install, app launch, OS signing, durable or protected commit.

## Canonical dependency names

Use PascalCase keys in the consumer `[dependencies]` and exact matching imports: `Installer` for root, `Trust` for trust, `Dmg` for DMG, `SignedDmg`, `Msi`, `Setup`, `SignedSetup`, or `InstallerPreview` for the corresponding child. Distribution names and Git origin/member selectors are unchanged. Keep exact reviewed lock pins and use explicit `CWANG=0`.
