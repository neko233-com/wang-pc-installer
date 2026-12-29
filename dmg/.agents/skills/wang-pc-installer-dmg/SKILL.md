---
name: wang-pc-installer-dmg
description: Write and inspect bounded pure Wang raw UDIF v4 DMG containers, distinguish container/FS/installation and safe macOS fixture proof.
---
# Wang DMG
- `BuildRawUdif(raw,"apm-device")` strict small APM input, <=8380416 bytes raw and <=8MiB output, per-region RAW/terminator and CRC/master, deterministic identifier, exact hashes; `device`/`partition` generic single-run only, no legacy compatibility claim. No sector/FS authoring. `InspectRawUdif` exact own metadata, `ExtractRawUdif` whole verified raw, no arbitrary XML or compression.
- Explicit stock0 affected RawUdif/ApmUdif VM/WBC4/4 each, independent generated goldens. Actual macOS stock0 writer pure APM UDRO, independent Apple legacy verify and readonly/nobrowse/noautoopen owned mount app file bytes/mode755, detached exact returned device, repeat output no overwrite. Native compiler/Mach-O/image receipt in README. OS raw HFS creation only optional maintainer input fixture, no pure HFS authoring/actual install/signing claim.
- Do not mount arbitrary or user images; only authorized own synthetic fixture, no execution, exact device detach. Optional independent RunMacFixture.py needs reviewed exact writer and SHA; Python/hdiutil not compiler/runtime application dependency. Pure writer never invokes external tools.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->
