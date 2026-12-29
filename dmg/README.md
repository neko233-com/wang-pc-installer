# wang-pc-installer-dmg

Pure bounded Wang UDIF v4 raw container writer and exact self-inspector for
macOS disk images. Not a renamed ZIP, not a general image parser, not a
filesystem authoring engine, not an installer or code-signing tool.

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
stock compiler (no fallback). Future pure verified filesystem authoring,
staged immutable .app managed copy/receipt/repair/uninstall, trusted signature
and OS notarization separate. No Linux installer.

[中文](README-CN.md) | [English API](docs/api/en/index.html) | [中文 API](docs/api/zh-CN/index.html)
