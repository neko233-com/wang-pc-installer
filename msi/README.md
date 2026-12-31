# Wang PC Installer — MSI authoring data and CAB

Pure `CWANG=0` package `wang-pc-installer-msi`, independent of the root
transaction planner. It creates **typed authoring rows and real uncompressed
CAB bytes**, not an MSI database or executable installer. No `.msi` suffix
is emitted, no filesystem/registry/service is modified, and no install,
upgrade, repair, uninstall, external process, or reboot is dispatched.

## Large distribution inputs

The plain and localized CAB planners accept up to 32 MiB of input and
hash members in 256 KiB windows. A 10,559,284-byte synthetic font-sized
member is covered in VM, WBC and stock native regression tests. WMSI0001 and
WMSI0002 retain their original 4 MiB wire limit and reject larger requests
before assembly. Do not send a larger CAB to an incompatible native parser.

The standalone [Cabinet module](src/Cabinet.wang) supports a caller-owned
output extent. Use Size and DataStart for 1–64 member sizes, then copy
verified bytes at PayloadOffset positions in chunks ending at 32 KiB
boundaries. Seal fills headers and each CFDATA checksum in place. It neither
chooses paths nor allocates a second complete cabinet. An MSI consumer owns
directory policy, database construction, source integrity and final readback.

## Use

Declare the child in an application v3 lock with the exact reviewed public
`wang-pc-installer` main snapshot and `subdir = "msi"`; e.g. alias `msi`.
No external package dependency or native provider is needed for this pure
phase. Import `msi`; build `ProductSpec` and `List<msi.FileSource>`, then
`msi.BuildPlan(spec, files)`. Check `Ok` and `Error` before reading rows.
Input is trusted authored bytes, not a directory scan. Synthetic examples
are in `integration/Fixture.wang` (fake bytes named App.exe are **not** a
PE and must never be installed).

- One x64 per-user (`ALLUSERS` absent) product, one ASCII 8.3 install
  folder below `LocalAppDataFolder`; own same-name Start Menu subfolder.
  File names are ASCII 8.3 basename only, no slashes/ADS/device stems,
  spaces, case-collisions or duplicates. This is deliberately a first
  bounded schema; long paths, multi-directory trees, version resource
  extraction, PE verification, multilingual text, per-machine, ARM64 and
  x86 are unsupported. Application vendor must select its unique folder
  name; this plan cannot inspect existing destinations.
- Distinct uppercase nonzero braced GUIDs for ProductCode, UpgradeCode,
  PackageCode and each file/shortcut component. Caller maintains stable
  UpgradeCode and stable component GUID/keypath for an unchanged resource;
  the product code changes for major upgrade and package code for any
  changed package. The plan validates within one snapshot only; audit
  prior releases separately. ProductVersion has exactly three canonical
  integers, limits 255/255/65535. No hidden UUID generation or fallback.
- 1–64 files, total payload at most 32 MiB; exact nonempty `.exe` entry must
  appear (not a PE validity claim), zero-length other files permitted.
  Rows are derived in input order; CAB names `F1`, `F2`, … exactly match
  File.Id and Sequence. Real MS-CAB 1.3, one uncompressed folder, 32 KiB
  CFDATA blocks, deterministic DOS date 1980-01-01, zero optional block
  checksums, SHA-256 of the complete CAB and each source. The plan's CAB
  SHA is not an authenticity or signature check. No compression or spanning.
- Properties, Directory, Component, File, Registry, Shortcut, Feature,
  FeatureComponents, Media, Upgrade, RemoveFile-directory and LaunchCondition
  rows are typed; nullable provider columns use documented absence (`""` in
  directory parent/upgrade bounds must become SQL NULL). One HKCU marker
  registry key path for each per-user component (ICE38-compatible intent),
  own shortcut with fixed file-target syntax and directory cleanup. Media
  Cabinet describes eventual embedded stream `#WangPayload.cab`.
- Older products are detected in `WANGOLD`; equal/newer detect-only in
  `WANGNEWER`, fixed condition `Installed OR NOT WANGNEWER`. Real major
  upgrade sequence/rollback is **not implemented or validated**. Same-version
  current product maintenance requires real installer testing. No custom
  action/shell text, arbitrary table SQL, or user CLI invocation.
- `ClassifyNativeOutcome` decodes an **already observed** Windows Installer
  raw status: 0 success, 3010 success/reboot required (not initiated), 1641
  success/reboot initiated. It does not launch or approve a reboot; all other
  values remain failures with original raw code.

`MsiPlan` is authoring data, not an immutable authority or security boundary:
checked classes have readonly fields but collections/bytes can be shared or
changed. A future database provider must reconstruct internal validated rows
from reviewed trusted inputs (including root signed manifest verification),
never execute caller-edited `MsiPlan` as instructions. No real package signing
or signature verification is established by this child.

## Actual focused proof

Compiler Wang1.0.10 SHA256 `f53016a392856729590194a02263f88c58ca3fbe30e0b8d2163335134beb3e18`, explicit stock0. Pure strict ownership source and focused VM/WBC 4/4 each.
Independent Python `struct` parser validates MS-CAB headers, folder offsets,
file order, lengths and block boundaries, plus byte-exact tiny golden.
System `bsdtar`/libarchive independently extracts all three synthetic files,
including zero length and NUL/non-UTF8 bytes. Tiny 117-byte CAB SHA256
`ba64cfb76cb7b7798fc39f650a0f7a560a90f727deef0612adb6d4c7a4d52ad0`; cross-block
32889-byte CAB (32767 + zero + 5 bytes) SHA256
`95587c5842ae2513ca0798da353e7abe0fa0ffbd99ac8c7d350aea57176f4963`.
`CWANG=0 bash RunProof.sh` runs these scoped checks; `bsdtar` and Python are
independent **test** tools only, not Wang runtime dependencies. `WANG_GATE_COMPILER`
selects exact verified Wang. Native compile optional `WANG_GATE_NATIVE_DIR`
(emits only ELF to caller-selected proof dir, not MSI).

## Native provider roadmap

Windows native database authoring must use compiler-owned Windows system
Installer APIs, stock0 without user SDK, WiX, foreign C toolchain or archive.
Open a private new MSI database using `MsiOpenDatabaseW`, fixed reviewed
schema and parameterized records (`MsiDatabaseOpenViewW`, `MsiViewExecute`,
`MsiRecordSetStringW`/`MsiRecordSetInteger`), `MsiRecordSetStreamW` for the
exact bounded CAB via a private exclusive temporary file; summary properties
and unique package code with `MsiGetSummaryInformationW`,
`MsiSummaryInfoSetPropertyW`, `MsiSummaryInfoPersist`; then commit and close
all handle owners. Inspect resulting database rows/embedded stream using an
independent read-back before atomic publish. No overwrite or reparse-point
traversal; verified output-path capability and error/unknown outcomes required.
Fixed standard Windows Installer sequence, no arbitrary action, signed
manifest binding and version/component continuity still require design and
real Windows validation. Use explicit no-restart policy for any later user-
approved installer execution, never silently dispatch. No Windows actual
proof yet and no production FileSpace IDs or user installation in tests.

## Official references

- [Microsoft MS-CAB](https://download.microsoft.com/download/4/D/A/4DA14F27-B4EF-4170-A6E6-5B1EF85B1BAA/%5BMS-CAB%5D.pdf)
- [Cabinet files](https://learn.microsoft.com/en-us/windows/win32/msi/cabinet-files), [File table](https://learn.microsoft.com/en-us/windows/win32/msi/file-table), [ICE38](https://learn.microsoft.com/en-us/windows/win32/msi/ice38), [Component table](https://learn.microsoft.com/en-us/windows/win32/msi/component-table), [Shortcut table](https://learn.microsoft.com/en-us/windows/win32/msi/shortcut-table)
- [Installation context](https://learn.microsoft.com/en-us/windows/win32/msi/installation-context), [Package codes](https://learn.microsoft.com/en-us/windows/win32/msi/package-codes), [Upgrade table](https://learn.microsoft.com/en-us/windows/win32/msi/upgrade-table), [Word Count Summary](https://learn.microsoft.com/en-us/windows/win32/msi/word-count-summary), [Installer function reference](https://learn.microsoft.com/en-us/windows/win32/msi/installer-function-reference)

Native actual: stock0 Linux amd64 target static ELF `da1aa6b085e397c791cbff57937fde69892fc71d8b61b932067f50d5516f105c`, built with empty PATH; cached amd64 guest on AArch64 Kiri (`blackengine-kiri-linux:local` exact image `sha256:13ed716f97b73e4fa73d23edd80b16226b37913827dbc021401ae4b2d2d8f4a1`), network-none, UID65534, cap-drop ALL, 128MiB/1 CPU. Guest output byte-identical to VM, both CABs pass independent parser and libarchive extraction; owned container removed. Guest ABI only, no physical x64 throughput or real Windows MSI claim.

## Exact installed child and Windows authoring feasibility

Source `4323b7a35444f1b272ed49db5f5ceb4bcfe18ba8`: fresh isolated one-row
application v3 child lock SHA256 `80647eabc00b2145efddc7d8f03c1a363780b16d3269b9750662a33e6e371633` unchanged after Git network disabled strict ownership3/69/22, actual VM no-dispatch status decode and stock0 Linux amd64 native link-only (ELF `53c7ff23c25188b0d4b214f5a610a09050584edb3ba5fc5dbd0eea5c50c2d5a9`). External Git is permitted for package acquisition/source custody; it is not a compiler/SDK dependency. Installed compiler-backed API 19/19 exact entries equal direct, deterministic Check, inventory provenance `c4e1698b464e2dfb0dbe83f54bcf35c21dfbf438285ebc7d619f1ef0cfeb2327`.

Independent **maintainer feasibility only**: on an actual Windows host,
`integration/WindowsComAuthoringProof.ps1` uses built-in Windows Installer
COM, no C compiler, WiX, download, signing or installer dispatch. It creates
a unique owned temporary synthetic MSI compound database (20480 bytes,
observed SHA256 `e61757e7bbd309ad7b13b2259680c497afbdeeef582bb0a35fa073aa72c12189`)
from the exact Wang 117-byte CAB, fixed Property/Directory/Component/File/
Registry/Media/Upgrade schema and bound records, embedded stream and summary.
Reopen read-only: exact ProductCode, UpgradeCode, PackageCode, version, x64
template, word count, absent ALLUSERS, 3 file / 4 component / 4 HKCU row / 2
upgrade records, byte-exact CAB readback and actual compound signature passed.
All own temporary artifacts removed. This creates a real **database**, but
NOT a complete executable installation package: no Feature/Shortcut/action
sequence, ICE or lifecycle acceptance. It is not a Wang-generated MSI or a
PowerShell runtime dependency; official compiler-owned direct msi.dll typed
provider remains pending. Never run msiexec on this synthetic fixture.

## Fixed native-provider request (pure, no database dispatch)

`BuildProviderRequest(spec, sources)` reconstructs validated rows and CAB,
then encodes `WMSI0001` into bounded bytes (max4,210,000). It accepts no
editable `MsiPlan`, arbitrary table names, SQL, native path, action or foreign
ABI. Header is 8 ASCII magic, little-endian u32 exact total size, u16 file
count and u16 reserved zero. Each of nine fields (ProductCode, UpgradeCode,
PackageCode, ShortcutComponentCode, version, product name, manufacturer,
install folder, entry file) is u16 ASCII length + bytes. Each ordered file
is counted basename, counted GUID, little-endian u32 exact size. Then u32 CAB
length and exact real CAB, no trailing bytes. Request SHA256 is a data digest
not signing, authority or encrypted data. Failure produces empty bytes. The
future compiler-owned reader must independently revalidate all fields, caps,
GUID/name uniqueness, file and CAB identities, offsets and lengths before any
OS write. Actual MSI native provider is still unavailable. The file plan now
requires compressed + mandatory Vital attribute 16896, so a later actual MSI
sequence cannot silently treat file install failures as optional. The prior
COM authoring feasibility (before this revision) remains historical.

Focused stock0 VM/WBC new envelope1/1 and affected plan1/1 each on f53016a;
independent Python parser validates exact510-byte request SHA256
`f05984ca073fe95b0a4522793e0df3cb4984158679fd95c729f6f4a1bba75eb0`
and embedded CAB hash. Current compiler-backed bilingual API21/21 deterministic
Check. No new Windows provider or live installation.

## Localized long-name plan (pure)

`BuildLocalizedPlan(LocalizedProductSpec,List<LocalizedFileSource>)` preserves explicit stable short aliases and exact long identities in MSI `short|long` fields (synthetic `LONGEX23.EXE|LongExample233.exe`). No environment-generated alias or silent rename. Fixed `NOT SHORTFILENAMES` records the long-name requirement; standard action sequencing is pending. Reject path separators, ADS, pipe, leading/trailing space/dot, device stems, and cross short/long case collisions. Same bounded CAB, 1–64 files and 32MiB payload; one bounded owner copy reuses the validated planner.

Locale pairs: 1033/1252 conservative ASCII and 2052/936 ASCII plus U+4E00–U+9FA5 (20,902 Han scalars independently roundtrip through Python CP936). No arbitrary Unicode or best-fit. Exact codepage, language, summary template, labels, and optional independently GUID-owned Start Menu/Desktop shortcuts with HKCU keypaths. Neither/either/both choices; only the product-owned Start Menu subdirectory may be removed, never the Desktop folder.

WMSI0001 remains the earlier ASCII contract, no localized native envelope. Compiler [stock0 candidate](https://github.com/neko233-com/wang-mig/blob/8b3b314023df0a2fff2bd960edaa42ee7736539c/docs/msi-stock-provider.md) cross-links but Wine ACL custody rejected with no MSI bytes. Physical Windows NTFS authoring, localized database codepage import and independent readback, standard sequence and lifecycle remain open. Pure VM/WBC and stock Mac native 4/4 each; adjacent legacy plan4/4 and envelope1/1 each VM/WBC on exact compiler f7ccb924. No user install or product migration.

Official references: [Filename](https://learn.microsoft.com/en-us/windows/win32/msi/filename), [Directory](https://learn.microsoft.com/en-us/windows/win32/msi/directory-table), [Shortcut](https://learn.microsoft.com/en-us/windows/win32/msi/shortcut-table), [SHORTFILENAMES](https://learn.microsoft.com/en-us/windows/win32/msi/shortfilenames), [Database codepage](https://learn.microsoft.com/en-us/windows/win32/msi/setting-the-code-page-of-a-database), [Summary codepage](https://learn.microsoft.com/en-us/windows/win32/msi/codepage-summary).

### Physical Windows independent localized reference (maintainer-only)

`integration/LocalizedCabinet.wang` re-creates the 117-byte CAB from the
localized synthetic plan; exact SHA256
`ba64cfb76cb7b7798fc39f650a0f7a560a90f727deef0612adb6d4c7a4d52ad0`.
On physical Windows, `integration/WindowsComLocalizedProof.ps1` used
built-in Installer COM, fixed 12 tables and parameter-bound rows, a new
owned temporary MSI and CAB only. It imported database `_ForceCodepage`
936 prior to schema rows, committed, reopened read-only, exported actual
codepage 936, verified language2052, Chinese product/vendor/file/shortcut
and summary strings, exact long EXE/folder short|long pairs, compressed
+Vital16896, three files, five components, five HKCU rows, two independently
owned shortcuts, only own Start Menu directory removal, long-name condition,
no ALLUSERS, exact embedded CAB117 and OLE header. Actual database 20,480
bytes, observed SHA256
`3d5327f7367d04b6b0051824f16b2c819d80969b5d99eb34e8e087730b875050`;
own artifacts cleaned. No installation or user product identity.

Separate physical Windows `integration/WindowsNtfsCustodyProof.ps1`
checked the provider's exact owner-token protected inheritable ACE on a
uniquely owned NTFS directory and inherited child, exact held path/volume/
identity; directory flags3 protected, child flags16 inherited, both
mask1F01FF. Revalidated the same owner/identity/ACL and marked deletion via
the held handle only; confirmed both absent. No path-based deletion or
global security changes. Maintainer C# Add-Type/PInvoke is for this proof,
not a Wang build/runtime requirement.

These two positive, different Windows OS primitives do not establish
end-to-end Wang stock MSI authoring; Wine candidate ACL red remains in the
compiler receipt and physical stock PE actual generation/readback remains
open. No installer execution, signing, standard sequence, ICE or lifecycle.

### WMSI0002 localized request (pure, separate version)

`BuildLocalizedProviderRequest(spec,files)` rebuilds the checked localized
plan, emits exact UTF8 binary framing and original uncompressed CAB; max
4,250,000 bytes, no arbitrary SQL/action/path, no mutable plan authority.
Header (little endian) magic8 WMSI0002, total:u32, fileCount:u16, shortcut
flags:u16 (Menu=1, Desktop=2), ProductLanguage:u16, Codepage:u16, reserved:u32
zero. Nine counted u16-length UTF8 fields: Product/Upgrade/Package GUID,
version, product/vendor, short/long folder, exact long entry. Enabled records
in Menu then Desktop order each contain GUID, short alias, long label.
File records preserve order: short alias, long name, GUID, size:u32.
Then CAB length:u32 and exact CAB bytes; no trailing data, no implied default.
Failure returns no wire bytes. The payload digest is not a signature.

Actual stock0 VM/WBC/Mac native 2/2 each, strict ownership. Independent
`integration/VerifyLocalizedEnvelope.py` decoded both exact golden wires,
canonical byte-repacked and rejected 1297 malformed/framing/repertoire,
collision, cap and CAB-shape variants; a valid opaque payload mutation
changes SHA but is not rejected as authentication. CN 699 B SHA256
`6a790ff6ff27dab076fc9a72171b345975e9415eba366d30ac2561792c40f391`;
EN 553 B SHA256
`8af1a564f0618bdef2e8e38b0b333abcb6548ce927c9b2b2324663b3857d565d`.
Both embed the exact 117-byte CAB. Current native WMSI1 C parser was
independently verified to reject both WMSI2 wires; its original known
WMSI1 positive still passed. No native localized path is enabled.

### Fixed managed InstallExecuteSequence (pure planning only)

`BuildManagedMsiSequence(spec,files,profile)` rebuilds checked localized
product data and returns a fixed 24-row standard sequence, two optional
product-owned CreateFolder rows (INSTALLDIR, own MENUDIR only), fixed
LaunchConditions and property constraints, and explicit required preflight
IDs. Requested profile allows only windows-x64/current-user/quiet/never
restart/reject-modified with install, major-upgrade, repair or uninstall
intent; unsupported modes fail empty. `CanExecute=false` always. The
preflight list is not proof, does not accept caller observations as
authority and dispatches nothing.

FindRelatedProducts25 precedes LaunchConditions100 and costing. InstallValidate
1400 precedes Initialize1500; RemoveExistingProducts1510 has fixed condition
`NOT Installed AND WANGOLD` and is inside the transaction before
ProcessComponents1600 (script-generating actions); Finalize6600 closes the
sequence. This placement is intentional rollback design, not an actual
rollback guarantee. Conditions include exact long names, no ALLUSERS and
`NOT RollbackDisabled`; only fixed REBOOT=ReallySuppress, no arbitrary
properties, force-all overwrite, service, custom action, reboot or application
execution. Create/RemoveFolder scope never includes Desktop or profile root.

A future managed provider must independently verify signature and exact
manifest/artifact, current standard user and context, held owned NTFS target
identity without reparse and actual long-name capability (SHORTFILENAMES
alone cannot prove a volume supports long names), rollback policy enabled
without changing it, exact operation-specific related/installed product
state, no unowned or modified target files, explicit authorization, and
postconditions before protected receipt commit. Never force REINSTALLMODE
to overwrite modified user data. On unknown outcome, reconcile, never replay.
Actual stock0 VM/WBC/Mac native pure tests2/2 each. Separate physical Windows
maintainer reference: `integration/WindowsComStandardSequenceProof.ps1`
authored and reopened a synthetic real 24,576-byte compound MSI through
built-in Installer COM. Exactly 14 tables, 24 ordered action rows (22
actual NULL conditions), two owned CreateFolder rows, four launch conditions,
REBOOT=ReallySuppress, no CustomAction/InstallUISequence, CP936/2052 precise
Chinese rows and summary, and exact CAB117 passed. SHA256
`30a6e153e52e1a93eb156d69b9d2df8855c46d9e089db3c7ee03038ef5ecc440`.
Only owned scratch was removed. No installation, registry mutation, reboot,
Wang-native database generation, ICE or actual lifecycle/rollback proof.
PowerShell/COM here are maintainer reference tools, not user build dependencies.

Official references: [standard execute sequence](https://learn.microsoft.com/en-us/windows/win32/msi/suggested-installexecutesequence),
[FindRelatedProducts](https://learn.microsoft.com/en-us/windows/win32/msi/findrelatedproducts-action),
[RemoveExistingProducts](https://learn.microsoft.com/en-us/windows/win32/msi/removeexistingproducts-action),
[RollbackDisabled](https://learn.microsoft.com/en-us/windows/win32/msi/rollbackdisabled),
[CreateFolder](https://learn.microsoft.com/en-us/windows/win32/msi/createfolder-table),
[file version rules](https://learn.microsoft.com/en-us/windows/win32/msi/file-versioning-rules).

- [Streaming distribution plan](docs/StreamingDistribution.md): separate WMSI3 32MiB held-stream metadata and exact pinned GUI font/OFL; separate from the WMSI1/2 native ABI.
