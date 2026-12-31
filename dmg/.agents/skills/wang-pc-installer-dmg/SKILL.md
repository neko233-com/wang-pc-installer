---
name: wang-pc-installer-dmg
description: Write and inspect bounded pure Wang raw UDIF v4 DMG containers, distinguish container/FS/installation and safe macOS fixture proof.
---
# Wang DMG
- `BuildRawUdif(raw,"apm-device")` strict small APM input, <=8380416 bytes raw and <=8MiB output, per-region RAW/terminator and CRC/master, deterministic identifier, exact hashes; `device`/`partition` generic single-run only, no legacy compatibility claim. No sector/FS authoring in this raw-container API. `InspectRawUdif` exact own metadata, `ExtractRawUdif` whole verified raw, no arbitrary XML or compression.
- Explicit stock0 affected RawUdif/ApmUdif VM/WBC4/4 each, independent generated goldens. Actual macOS stock0 writer pure APM UDRO, independent Apple legacy verify and readonly/nobrowse/noautoopen owned mount app file bytes/mode755, detached exact returned device, repeat output no overwrite. Native compiler/Mach-O/image receipt in README. OS raw HFS creation only optional maintainer input fixture, no historical pure HFS authoring/actual install/signing claim.
- Do not mount arbitrary or user images; only authorized own synthetic fixture, no execution, exact device detach. Optional independent RunMacFixture.py needs reviewed exact writer and SHA; Python/hdiutil not compiler/runtime application dependency. Pure writer never invokes external tools.

- `BuildHfsxRaw(volumeName,List<HfsEntry>)` independently creates case-sensitive HFSX v5/APM per TN1150, fixed 2MiB volume, <=32 parent-first entries and <=1MiB combined bytes, explicit ASCII paths/modes, regular files and directories only, fail-empty. Compose with apm-device raw UDIF. Actual stock0 pure VM/WBC2/2 and Mac native, independent exact readonly slice fsck and mount four owned synthetic files/modes including empty, detached, no overwrite or execute; see README hashes. No general HFS parser, signature trust, links, xattrs, journal, install or actual user app. Independent OS validation optional maintainer only.

- `CheckManifestBundle(canonicalManifest,payloads)` and `BuildManifestDmg(volumeName,canonicalManifest,payloads)`: exact same-repo canonical root manifest, macOS AOT one .app/Contents, ordered path/count/size/SHA, nonempty Info and declared executable, <=1MiB and 32 projected entries, only entry0755. Pure cheap preflight VM/WBC2/2, actual Mac arm64 full new image read-only mounted four payloads/modes and detached. Full interpreted checksum timed out, not claimed. Owned output caller-mutable; recheck exact digest, status payload_integrity_only never publisher trust. No host traversal/signing/install.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

- Exact cold public adapter source5530a605: two typed v3 rows same-commit root and child, lock `13fdb3b1328ed25cfc4dc24b50d4eda83d47b9a09c6f67eaf73ca01216f9063a` unchanged, strict9/353/59, actual native Mac cold image byte-identical to previously mounted direct-source output; locked API17/13 same entries deterministic Check. No duplicate mount/install.

- Large GUI profile: PlanManifestHfsx16 + NextHfsStreamWindow + PrepareHfsx16UdifTail. Fixed 16MiB HFSX/APM, <=15MiB declared payload, <=32 entries, 256KiB windows, raw SHA/volume CRC only declared; no whole-payload proof, image output/publication or apply. Actual existing pinned font and OFL verified 41 held windows on stock0 Mac; no copy or large image. Incremental SHA and held writer pending.

- Independent maintainer VirtualLargePlan + VirtualLargeStream actual complete virtual byte stream oracle, four exact payloads and 16,814,167B digest/CRC/UDIF verified, no large image output; requires exact known probe SHA and prior synthetic app, never executes app. Wang verification/publication false until native held stream provider.

- OpenHfsx16Stream/Next(expectedOffset)/Receipt/PrepareTail/Abort: private consumptive recipe, <=256KiB bounded owned chunks, one held reader/file, exact size/read length, actual 74 raw chunks+tail and CRC matching virtual independent oracle. Source list copy, stale/no replay, terminal errors, explicitly abort incomplete cursor. Caller-declared raw SHA/same-size mutation not proven; no image write/publisher/install. VM/WBC2/2 scoped, actual Mac stock0 large stream no output.

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `Dmg`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
