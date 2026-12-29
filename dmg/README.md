# wang-pc-installer-dmg

Pure bounded Wang UDIF v4 raw container writer and exact self-inspector for
macOS disk images. Not a renamed ZIP, not a general image parser, not a
general filesystem authoring engine, not an installer or code-signing tool.

- `BuildRawUdif(raw,variant)` accepts a supplied 512-byte-sector-aligned raw
  image, 512..8,380,416 bytes; total output <=8MiB. No compression, encryption,
  segmentation or filesystem creation. `device` and `partition` are narrow
  generic single raw-run variants; no OS legacy compatibility claim. Explicit
  `apm-device` supports narrow 512-byte APM records (DDM declared512/2048,
  <=32 contiguous map entries, first Apple_partition_map, HFS/HFSX/free only,
  trailing raw region). Generic device/partition refuses an APM signature to
  avoid misleading whole-run output. Invalid/unsupported layouts fail closed.
- UDIF `koly` 512-byte trailer, XML plist `blkx`/`mish`, exact sectors, raw run
  and terminator, CRC32 over data/regions and big-endian aggregate master CRC,
  deterministic segment identifier. For APM, separate DDM, map, volume and
  trailing regions, exact raw bytes (not sparse loss), bounded conventional
  legacy resource metadata. SHA256 receipt for source and output; CRC/SHA are
  integrity identifiers, not publisher authentication.
- `InspectRawUdif` reconstructs only this writer's exact metadata and CRC,
  refuses any noncanonical metadata/offsets, no arbitrary XML parsing,
  decompression or partial result. `ExtractRawUdif` returns verified raw bytes
  only after exact own-format inspection. Underlying filesystem not validated
  by container parser. No generic DMG/APFS/HFS+ authoring, mount or file
  mutation in library APIs. In-memory bounded scope only, future streaming.

Format field references (structural interoperability facts, independent code):
[libmodi UDIF format description](https://github.com/libyal/libmodi/blob/main/documentation/Mac%20OS%20disk%20image%20types.asciidoc),
[libdmg field layout](https://github.com/planetbeing/libdmg-hfsplus/blob/master/includes/dmg/dmg.h),
[Apple disk image overview](https://support.apple.com/guide/disk-utility/create-a-disk-image-dskutl11888/mac).

## Actual evidence

Exact pure source VM/WBC 4/4 each (API 7 inventory entries: 5 public curated, 2 internal structural only), independent Python golden generic device,
partition and six-sector APM, corrupt raw/metadata/offsets/invalid map rejected.
Actual Mac arm64 stock0 native fixture writer from scalable compiler (public Wang-mig source48099702719ca67bac8ef03a930394c619a7e529)
SHA256 `4cbf3d6fc4c6be2be0097baa5301ec66750ab8fe5ea922af9f2a20d4e21d5295`,
Mach-O SHA256 `596607389cd9564b2d7dc2c93ba1a98210527ce3b93e1e6f270312bf406169ec`.
Clean HOME/empty PATH build and actual writer; optional **maintainer-only**
macOS OS raw HFS input fixture (`hdiutil makehybrid` on owned synthetic .app),
raw 921600 bytes SHA256 `233633446df54e496bb327751d27c16a19b5cae3e509b8d4ea1d609c568c260a`.
Actual pure APM UDRO 926389 bytes SHA256
`d037ab110f297d773977d5b6d6f8b0aa9ccf166283e03bc85dc3b9fc8f20f8b3`,
all raw sectors unchanged. Repeat output refused `AlreadyExists`, exact image
and input hashes unchanged. Independent Python parsed four exact regions and
CRC/master `72DE840C`. Apple `hdiutil imageinfo` and full verify VALID for each
region/master; modern `diskutil image info` identifies uncompressed read-only
UDRO, HFS volume. Actual verified readonly/nobrowse/noautoopen owned mount,
`Writable=false`, Info.plist, resource and executable bytes exact, modes644/644/755;
never executed app, exact returned owned disk detached successfully, image
hash unchanged. No actual installation, pure filesystem authoring or user
app operation. Earlier generic whole raw-run wrapping the APM source was
recognized by modern diskutil info but legacy hdiutil verify rejected; explicit
per-region APM path closes the exact fixture compatibility, no blanket claim.

    CWANG=0 wang check .
    CWANG=0 wang test tests/RawUdif.test.wang --strict -j1
    CWANG=0 wang test tests/RawUdif.test.wang --strict --wbc -j1
    CWANG=0 wang test tests/ApmUdif.test.wang --strict -j1
    CWANG=0 wang test tests/ApmUdif.test.wang --strict --wbc -j1

Optional independent maintainer golden: `python3 -B integration/GenerateGolden.py --check` and
`python3 -B integration/GenerateApmGolden.py --check`. For actual optional OS
fixture, compile `integration/WrapRaw.wang` explicit CWANG=0 for macOS arm64,
then `CWANG=0 python3 -B integration/RunMacFixture.py --binary <reviewed writer>
--sha256 <exact sha>` only when explicitly authorized to mount its own synthetic
image. The command only wraps explicit held raw input and writes a new-only
image; no replacement. OS tools and Python are independent test fixture tools,
not application build/runtime dependencies. Raw input HFS authored by OS fixture,
not claimed pure HFS creation. Native actual verification requires supported macOS
stock compiler (no fallback). Broader filesystem authoring and
staged immutable .app managed copy/receipt/repair/uninstall, trusted signature
and OS notarization separate. No Linux installer.

[中文](README-CN.md) | [English API](docs/api/en/index.html) | [中文 API](docs/api/zh-CN/index.html)

## Pure HFSX v5 authoring (new bounded profile)

`BuildHfsxRaw(volumeName, entries)` authors an actual case-sensitive HFSX v5
volume with an Apple Partition Map, based on [Apple TN1150](https://developer.apple.com/library/archive/technotes/tn/tn1150.html).
No supplied raw filesystem, source directory traversal, OS tool or user C
toolchain. The in-memory authoring profile is a fixed 2MiB HFSX volume
plus 64 sectors of APM (2,129,920 raw bytes), 4096-byte allocation blocks,
one allocation bitmap, empty extents overflow B-tree, one catalog header
and one sorted leaf with exact folder/file/thread records, contiguous data
fork extents, primary/alternate volume headers. Deterministic ordered input,
fixed timestamp and zero reserved bytes. `HfsEntry.Parent=-1` selects the
volume root; otherwise it must index a preceding directory. 1..32 entries,
combined regular data <=1MiB, portable ASCII names <=64 bytes (volume <=31),
sibling case aliases/path separators/dot-leading names rejected. Directories
must have empty data and no executable flag, mode0755; regular files mode0644
or0755. Empty files supported. Failure returns empty Raw. Feed Raw into
`BuildRawUdif(raw,"apm-device")`.
No Unicode normalization, symlinks, hardlinks, xattrs, resource forks, ACL,
journal, compression, sparse forks, general HFS reading, publisher signing,
manifest verification or managed install. Caller supplies explicit file bytes.

Actual stock0 affected VM/WBC 2/2 each in `tests/Hfsx.test.wang`. Strict
6 modules/232 functions/29 structs on `integration/BuildHfsx.wang`.
Actual native Mac arm64 (same exact scalable compiler SHA above), built
with empty PATH/clean HOME; Mach-O SHA256
`b412a7eacd290f2d6085c004d8aa3b472ca7823da47894c8016d0d4cc3169e9c`.
Pure raw SHA256
`ce0c48f969800f0ff62c52a61c8f7802c8e5b7d06cefe39734ab8b27186521e4`,
DMG SHA256
`483eecad00ef61951300dcd9989610e6509e0dbc95753caf0d462cc69d215405`.
Optional independent macOS tools verified all three CRC regions/master
`EEDAEA74`, recognized UDRO and HFSX. The regular raw-file fsck probe
could not query device block size; exact read-only nonmounted fixture slice
then passed `fsck_hfs -fn` (exit0, case-sensitive, extents/catalog/hierarchy/
allocation/volume metadata all checked, reported a raw-device permission message but completed all checks). Detached that exact disk.
Separate readonly/nobrowse/noautoopen mount at an owned temporary path:
Writable=false, all four files byte-identical including empty file, exact
0644/0755 file and 0755 directory modes. No execution, no install; exact
returned disk detached, repeat new-only writer refused AlreadyExists and
image SHA unchanged. Unlike the historical makehybrid test, this filesystem
and APM were entirely authored in Wang; independent tools used only for
maintainer verification. Broader filesystem and real managed installer
lifecycle remain separate.

    CWANG=0 wang test tests/Hfsx.test.wang --strict -j1
    CWANG=0 wang test tests/Hfsx.test.wang --strict --wbc -j1

## Manifest-bound small macOS app packaging

`CheckManifestBundle(canonicalManifest,List<BundlePayload>)` and
`BuildManifestDmg(volumeName,canonicalManifest,payloads)` consume the existing
installer root manifest API (same repository; use an exact locked root+DMG
child graph). Reparse canonical manifest: macOS AOT only, exactly one
`.app/Contents/` tree, exact ordered paths/count, byte size and SHA256 for
every copied payload, <=1MiB aggregate, <=32 projected entries including
directories. Require nonempty exact `Info.plist` and declared executable.
The initial manifest has no arbitrary executable-mode field: the sole
declared entry is 0755, other regular files 0644, directories 0755. No implicit
filesystem traversals or extra payloads; invalid selection returns empty
result. `CheckManifestBundle` performs cheap integrity-only validation
without volume allocation; `BuildManifestDmg` performs the same admission and
volume name/geometry checks, returns independent image bytes and SHA256
manifest/raw/image receipt. Caller-owned bytes may subsequently be mutated;
recheck the digest before use. Both success statuses
`payload_integrity_only` explicitly do **not** establish publisher trust.
No Mach-O architecture, Info.plist semantics, codesign or notarization
validation. The separate trust child performs Ed25519 verification; this
adapter never accepts caller boolean authority, installs files or executes
anything. WBC packaging, other executable mode declarations and larger
streaming are separate.

Exact source development used a committed root snapshot at
`527b4cf72a43f1f0e14e100208edc4c06ccb3d17`, isolated local path adapter,
same compiler SHA above. Strict integration 9 modules/353 functions/59
structs, zero diagnostics. Pure preflight and negative VM/WBC 2/2 each
(missing/extra, size/hash/path/traversal/audience, wrong bundle/Info). Initial
full image checksum under interpreted test exceeded a bounded time budget;
preflight test does not claim full VM/WBC image generation. Actual final
stock0 Mac arm64 native integration `BuildManifestDmg.wang` with clean
HOME/empty PATH, Mach-O SHA256
`6699ea7f077dcfa4c9a34539760f2eb054e09f5507eb7d1d9038ec2a488f1781`.
Manifest SHA256
`02730957ddc21d864359ca6ec55f7cf18f0167cfa7509c9f431f7eee24a42cb8`,
raw `ad30444db95a036ab6b7ff9b451f8def361bc5f6300a96564a33fee1233a35ce`,
image `f8001ca07b0d9fde24cb32b5f59f4514102d7998e17ee33b7189420e96a2b8c7`.
Two native runs with final/preceding equivalent implementation produced
byte-identical images. Independent hdiutil verify all three region/master
CRC `AED4328E` valid, actual new image owned read-only mount, four exact
payload bytes including empty file, executable-only 0755, other files 0644,
directories0755. Detached exact returned disk; no app execution. Repeated
new-only output refused AlreadyExists, SHA unchanged. No real user install.

### Exact cold manifest adapter consumer

Public source `5530a6052b934b536e6d51048824d67dea414f22`: fresh named typed
DMG child acquisition selected the same-commit root, two v3 rows and unchanged
lock SHA256 `13fdb3b1328ed25cfc4dc24b50d4eda83d47b9a09c6f67eaf73ca01216f9063a`.
Explicit stock0 strict 9/353/59; clean HOME/Git-only PATH for source custody,
native Mac arm64 Mach-O SHA256
`7c33ae9f5a3bae88b42c1ab8d361e79b52297b4678d50f2e00d4d0a7b00fc990`.
Actual cold binary ran with empty PATH, produced the same manifest, raw and
image SHA256 as direct-source actual native above. DMG byte-identical to
already independently mounted image; no duplicate mount or real install.
Exact locked API projection deterministic Check 17 entries/13 curated,
all entries identical to checked direct-source inventory; provenance inventory
SHA256 `a11437c51b376ad24a7360464b2dcbcc69ac0c5c192fe7a5728a9acdc8bcb9f5`.

### Realistic bounded GUI distribution recipe (plan only)

`PlanManifestHfsx16` produces a fixed 16MiB HFSX v5 volume with a 64-sector
APM and exact UDIF image length from a canonical macOS AOT manifest. At
most 12MiB of declared aggregate payload and 32 projected directories/files;
no allocation of the complete payload or image. Emit the metadata prefix,
ordered nonempty file extents using `NextHfsStreamWindow` (<=256KiB), zeros
for block padding/free space, the 512-byte alternate volume header at its
exact offset, and reserved zeros. Empty files have no raw extent. Revalidate
each file extent and digest in the future writer; the recipe itself is not
authority. `PrepareHfsx16UdifTail` rebuilds the recipe, checks declared raw
CRC by composition with the exact DDM/APM CRC and declared volume CRC,
then formats the bounded three-region UDIF XML/koly tail. A valid combination
does not establish real volume bytes or raw SHA. No full image is built or
published; `WholePayloadVerified=false`, `DigestVerified=false`, and
`PublicationSupported=false`. Incremental SHA256 and held new-only writer,
actual streamed output, independent image verification and signed app
identity are separate pending gates.

Actual stock0 Mac arm64 strict integration 10 modules/363 functions/64
structs, compiler SHA256 `13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4`,
Mach-O `2250d22b9ff1ff3592376df862712481729aaa4159830bcc3267a45982644c19`.
Clean HOME/empty PATH, one held 10,559,284-byte pinned NotoSansSC font read
in 41 exact <=256KiB windows and OFL license; independent SHA256 before/after
unchanged (font `d45f67f0a7c0ca3f256950777ce6a61cc7ce5f9696d02900cbbaac25f8aa7d16`,
license `2053744949540e32c4bc1e2cea901edf80102d694fe52b424f2769aa8fe8bec2`).
Manifest `b2d6e007382835a6eedde23bdfa11cf5d7dbfa5c43fad5aeb0519a7ee6668ed5`;
layout `168f4a23e9f9ec1a567656843b996ce36370ac9c7f86b59ec104d18aef819e09`;
prefix `1a01ef21ef466451495f77601e7f0aa3134b25e1b965e381117acff92cb3265b`.
Declared payload 10,860,788 bytes includes prior synthetic app + Info
metadata (not reread in this gate); raw 16,809,984 bytes, used-data-end
10,981,376, image 16,814,167, tail 4,183. Font/license not copied, no
mount or launch. Targeted VM/WBC 3/3 each, old RawUdif and ApmUdif goldens
2/2 each per lane. Whole-font host SHA is independent read-only fixture
verification, not an implemented incremental Wang image hash or publisher proof.

### Independent full virtual-stream golden (no image output)

An independent maintainer tool, `integration/VirtualLargeStream.py`, composes
the exact native `integration/VirtualLargePlan.wang` metadata prefix and tail
with all four actual payload bytes and zero gaps **directly into bounded host
SHA256/CRC state**. It neither creates a large raw/DMG file nor executes the
payload app. The known benign fixture app was rebuilt byte-identically using
the same stock0 compiler (296752 bytes, `b477180f8324d6e0dbbcd3a4b3b4a661cfc171560e090aa7cd87a2d890e54562`);
see [signed fixture build instructions](signed/README.md). Compile the plan
entry as a Mac stock0 native executable in an isolated exact same-source root
dependency adapter. Strict 9 modules / 272 functions / 55 structs; known
recipe probe SHA256 `293f83f2f8e21667320c15a6b68ad9e999c6a09fca851590e8ff40f46ae2cfe9`.
The tool refuses any other probe hash, then runs only the known probe with
empty PATH, CWANG=0 and supplied owned temporary HOME. Supply the exact
synthetic app and existing pinned public NotoSansSC and OFL files; no copies.

    python3 -B integration/VirtualLargeStream.py --probe /exact/known-probe --home /owned/temp/home --app /exact/synthetic-app --font /exact/NotoSansSC-Regular.ttf --license /exact/OFL-NotoSansSC.txt

Actual independent virtual raw SHA256
`933640c0e68986f2e99f72e114dd5519931260d31b3d5781895d9af7dc47d85c`,
raw CRC32 3db5fc58; three region CRC32 7101098c / 66ac5588 / 6bf8130a,
master e4508472. Actual Wang tail from those exact calculated residues
SHA256 `d5165bc401a6892b5533da4b211c99502844bad74d931ba166042fe521729fb1`,
independently parsed UDIF XML/koly and blkx ranges/CRC. Full virtual
16,814,167-byte image stream SHA256
`4f56826a54f69e9a2d5fbc09e804390bab0f70602fff1768d79e4612d68a3466`.
All four SHA/size declarations match independently streamed input; no
full-payload allocation, image write, mount, launch, trust or publication.
The Wang recipe/tail flags remain false: the independent host golden is
a future native streaming gate oracle, not Wang-integrated output.

### Consumptive native Wang chunk cursor

`OpenHfsx16Stream(volumeName,canonicalManifest,sourcePaths)` privately rebuilds
the recipe, copies the ordered path list (exactly one caller-authorized path
per plan file), and returns `HfsStreamCursor`. No file is read until `Next`.
Call `Next(expectedOffset)` and consume only its independently owned returned
bytes; never replay or mutate emitted data. Each nonempty chunk is <=256KiB,
with metadata, file, zero padding, alternate and tail kinds. One held reader
through each file, exact declared size before/after each read and exact window
length, explicit close at EOF; empty file also opened/size checked/closed.
Held identity avoids a pathname reopen between chunks; same-size concurrent
mutation is not established by size/CRC, and caller-provided source paths
are not publisher authority. Source error closes descriptor and makes the
cursor terminal (no automatic replay); wrong offset returns no bytes with
unchanged position. Explicit `Abort()` closes any unfinished reader; do not
abandon an active cursor. Cursor is process-local, no crash resume.

`Receipt()` gives emitted count, raw/image completion, and raw/volume CRC
after raw completion. At `raw_complete`, supply independently calculated
raw SHA and exact matching CRCs to `PrepareTail`; it validates only SHA shape
and both CRCs against bytes consumed by this cursor. A successful preparation
admits one canonical tail chunk, and completion never emits another chunk.
The cursor emits CRC-checked bytes, not a whole SHA/publisher proof or writer.
`WholePayloadVerified=false`, `PublicationSupported=false` remain explicit.

Actual Mac arm64 stock0 `integration/StreamLargeFont.wang`, strict10/375/67,
compiler SHA256 `13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4`,
Mach-O `e1d73f6c2b86c35c6680a4a74352188d0e669ba54530b210dd35896fa3a2d2c1`.
Run from the already-authorized common project root with relative read paths:
exact tiny Info.plist and prior reconstructed synthetic app in a disposable
owned sibling, existing pinned public font/OFL unchanged. Five arguments
Info/app/font/license/known-absent owned path. Empty PATH/clean HOME, actual
74 raw chunks (45 file,27 zero, metadata and alternate), selected five exact
chunk SHA values, raw CRC `3db5fc58`, volume CRC `6bf8130a`, exact tail SHA
`d5165bc401a6892b5533da4b211c99502844bad74d931ba166042fe521729fb1`,
image emitted count 16,814,167, all matching independent prior virtual oracle.
All four independent whole input SHA before/after unchanged, no image written,
no app launch. Source list mutation, stale calls, wrong tail CRC/digest shape,
duplicate tail, EOF, missing source, wrong size and terminal abort actual.
Scoped pure VM/WBC2/2 each for creation/metadata/replay/abort, no large
interpreted stream claim. Initial fixture absolute path outside sandbox
refused; no grant widened. Own tiny staging files cleaned.
