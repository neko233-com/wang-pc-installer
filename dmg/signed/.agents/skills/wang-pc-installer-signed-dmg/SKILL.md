---
name: wang-pc-installer-signed-dmg
description: Create bounded macOS arm64 AOT DMG from exact independently signed manifest and explicit payload bytes, without installation or OS signing.
---
# Signed DMG optional child
- Use exact same-repo root/dmg/trust dependency locks, independently provisioned canonical trust policy and expected revision. No caller boolean trust.
- CanonicalBundleInfo generates exact five-key XML from ID/version/entry. IsMacArm64Executable bounded thin ARM64 ALL/macOS LC_BUILD_VERSION/LC_MAIN in __text, structural only. No general XML or executable loader.
- CheckSignedBundle verifies actual Ed25519, policy/audience/key/floor/revision/revocation and private copied exact paths/sizes/SHA, canonical plist and architecture. BuildSignedManifestDmg then delegates exact pure HFSX/APM UDIF. <=1MiB total, <=32 entries; status publisher_manifest_verified only, not OS signature; ExecutionSupported false. Reverify image digest before using caller-mutable bytes.
- Explicit stock0 Identity tests VM/WBC2/2; actual Mac arm64 native independently signed real tiny AOT synthetic app, valid plus hash-correct conflicting ID/version/executable/extra XML/architecture and policy/signature/payload refusals. Exact read-only mounted payloads and plist/modes, detached without execution/install. README exact hashes and reproducible public fixture.
- Never sign a real user app or retain private keys; optional independent maintainer GenerateGolden.py uses explicit OpenSSL3 solely synthetic fixture; default Wang build/runtime no external toolchain. No arbitrary mount, execution, trust mutation or install.
<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

- Exact cold source8bc789c7: four same-repo typed v3 rows, unchanged lock `ccbb823bf240beae024cba46948f76223424b56fbe1209a6f76deedc2a38fbfa`, strict12/376/65, actual Mac arm64 empty PATH cold native all positive/negative and byte-identical image to independently mounted direct-source receipt, API8/6 exact deterministic locked projection. No duplicate mount/execution/install.

- Separate explicitly authorized developer marker-only fixture: RunSignedDeveloperFixture.py pins exact public JSON/key/image/Mach-O hashes, independently reverifies signatures and read-only mount, exact three-file new-only copy to fresh owned temp, detaches, directly runs only known marker with empty PATH/owned HOME/3s, actual exit0/expected stdout, temp removed. No arbitrary app, LaunchServices, registration, install or OS signature. Requires explicit --execute-known-marker; never run on a user app.

- PrepareSignedHfsx16 and CheckSignedHfsx16: exact independent expected trust-anchor SHA/revision + publisher policy/Ed25519, same canonical 16MiB layout, <=12MiB declared and <=32 entries, canonical Info declaration; latter held actual Info and <=65568B Mach-O prefix, resource bytes unread. Actual stock0 Mac metadata and five negatives, synthetic public-only signatures5/5 and scoped VM/WBC2/2. Valid signature over wrong resource SHA is still only declared. WholePayloadVerified/PublicationSupported/ExecutionSupported/ProtectedCommitSupported=false. No app execution, full image, OS signing or install.

- VerifySignedHfsx16Stream / PublishSignedHfsx16StreamNew require core3f3aa825 stock0, independent expected image SHA, exact signed manifest/anchor, actual emitted Info/entry-prefix binding, incremental per-file/raw/image SHA and CRC, <=256KiB chunks. Actual one Mac ordinary cooperating new-only 16,814,167B image exact oracle digest, repeated target refusal, OS verify+readonly mount/detach exact font/OFL and mode; no execution/install or protection, durable=false. Verify mode no write and wrong resource/expected image refusal. No source snapshot/hostile same-UID guarantee; explicit cleanup attempts only, no replay/delete after commit uncertainty.

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `SignedDmg`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
