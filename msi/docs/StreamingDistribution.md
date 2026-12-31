# WMSI3 bounded held-stream distribution plan (not implemented)

## Why a separate profile

The legacy WMSI1/WMSI2 provider envelopes cap aggregate payload at **4 MiB**.
The separate in-memory plan APIs now support 32 MiB with windowed SHA-256. That limit is intentional
and cannot ship the existing official GUI font alone. At the committed
GUI snapshot `28a00dacea6dc8655719cb80800801691795775a`, the exact tracked
assets are:

| Asset | Bytes | SHA-256 |
|---|---:|---|
| `fonts/NotoSansSC-Regular.ttf` | 10,559,284 | `d45f67f0a7c0ca3f256950777ce6a61cc7ce5f9696d02900cbbaac25f8aa7d16` |
| `fonts/OFL-NotoSansSC.txt` | 4,388 | `2053744949540e32c4bc1e2cea901edf80102d694fe52b424f2769aa8fe8bec2` |

Combined 10,563,672 bytes, before any application code. Both exact bytes and
license notice must be packaged when this font is selected. No font download,
silent font substitution, system-font extraction or stripping license. Custom
fonts are explicitly selected by the application/user; verify allowed format,
content SHA and accompanying permitted license/notice, exact logical path and
size independently. A requested unavailable/unsupported/oversize font is
an explicit error, never a different font.

## Proposed bounded protocol and custody

- Keep WMSI1/2 unchanged. New metadata-only WMSI0003 envelope, explicit
  profile: max **32 MiB aggregate**, 64 files, 64 KiB bounded descriptor,
  same checked short|long aliases, stable GUIDs, locale, optional shortcut
  flags and fixed managed sequence contract as WMSI2. Each file records exact
  size and 32-byte SHA-256 from independently verified signed manifest.
  CAB size/order is derived before writing; no whole payload or arbitrary
  SQL, path, action or ephemeral handle IDs in canonical package metadata.
- A separate native-only typed capability input maps exact ordered files
  to already-owned distinct held *readers* in the current app, validated
  against the existing bounded registry (64 slots). No raw OS handles or
  arbitrary path injection, no reopen or silent retry. Check expected exact
  sizes before/after, read monotonically and verify EOF; stream bytes once
  while computing each file digest. A held source may be mutable, so do not
  claim snapshot semantics; any bytes differing from signed digest fail.
- Construct exact uncompressed MS-CAB header/file table with known lengths
  and deterministic F1..F64; stream 32 KiB CFDATA blocks across file
  boundaries, bounded scratch write/read buffers no more than 64 KiB.
  Reuse the existing SHA-256 compression primitive with independently
  checked incremental init/update/final state and standard padding. Hash
  each file and the exact full Cabinet while writing; after MSI commit,
  stream-read the embedded Cabinet and verify exact structure,size,digest
  and required typed row/summary values. No whole CAB or full database
  result marshalled through `bytes`. Numerical bounds: <=32 MiB payload,
  <=1,024 data blocks, <=33 MiB Cabinet, <=40 MiB generated database;
  <=80 MiB owned scratch budget (CAB + database + bounded metadata/IDTs).
  These are application bounds; actual OS Installer allocation, disk and
  throughput must be measured separately.
- Win64 stock target currently offers a held byte reader and new-only
  NTFS held rename, but generic native held-new-writer ops86–89 are explicitly
  unsupported (verify latest compiler before relying). Proposed publication
  uses only exact accepted Windows capability: new DB in owner-private
  held scratch on same NTFS volume, verified identity, bounded streaming
  artifact digest, move to secure random exclusively reserved destination
  sibling, clean all owned scratch before final atomic new-only publication;
  never overwrite existing artifact or remove unverified paths. Alternative
  generic Windows held writer is a separate prerequisite. If any cleanup or
  publication becomes unknown, fail closed/reconcile exact receipt, never
  replay or remove an unknown destination. Return only structured artifact
  receipt (bytes/digest/verified output identity/status), no whole database
  bytes. Explicit output path/capability is separate from portable metadata;
  no path from signed manifest can grant arbitrary filesystem authority.
- Fully local production posture: stock `CWANG=0`, compiler-bundled reviewed
  Windows system provider, no installed WiX/SDK/C compiler/library and no
  network. Actual signing and managed application state/install/removal are
  separate gates; authoring a compound DB isn't authorization to install.

## Acceptance gates (open)

1. Independently validate canonical metadata, file identities/aliases/GUIDs,
   sizes/digests, locale/flags, exact header/table arithmetic, cap boundaries,
   and fixed typed writer. Tiny malformed/truncated/collision/over-cap,
   changed held source, short/excess read, bad digest/stream/order and
   preexisting destination refusals before output. Independently test the
   incremental hash on split/padding boundary vectors prior to any large
   authoring fixture; no new crypto algorithm.
2. Tiny actual physical Windows stock0 native writer/readback, held input,
   output/cleanup and exact contents. No installation, user registry,
   reboot, real product identity or unsafe cleanup; unknown fails closed.
3. Only after those pass, one exact bounded existing GUI font+OFL fixture
   at the pin above (plus synthetic app marker if needed); independent CAB
   extraction and embedded DB stream SHA/bytes check, actual native
   memory/disk bounds and no hidden downloads or substitution. Reuse the
   same data, no repeated huge artifact, no >32 MiB payload fixture unless
   a separately justified scope. No physical font/rendering performance claim
   from installer bytes. Custom font proof separately checks chosen content
   identity + permitted notice and explicit unsupported/oversize rejection.

Current WMSI2 common writer in compiler scratch is not yet public native
support; previous physical Windows COM localized reference and separate NTFS
primitive reference passed, but stock Wang end-to-end provider execution is
still open. WMSI3 is design only, **not** accepted by current WMSI1/2 parser
or a usable installer.
