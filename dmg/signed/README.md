# wang-pc-installer-signed-dmg

Opt-in pure Wang signed-manifest-bound macOS arm64 AOT DMG authoring, separate
from the integrity-only DMG and signature-only trust children. Explicit official
stock `CWANG=0`; same-repository root, dmg and trust typed lock. No user C
toolchain/archive, no actual managed installation, no OS signature/notarization.

## Exact narrow profile

- `CanonicalBundleInfo(productId,version,executable)` reconstructs exact
  ASCII XML bytes with only five explicit keys: bundle identifier, executable,
  package type APPL, CFBundleVersion and CFBundleShortVersionString (both
  exactly canonical numeric release version). No DTD/entity/alternate XML
  parser, duplicate/unknown keys or silent formatting normalization. Root
  manifest grammar validates product, version and single executable component.
  [Apple bundle version](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleversion)
  and [short release version](https://developer.apple.com/documentation/bundleresources/information-property-list/cfbundleshortversionstring).
- `IsMacArm64Executable(bytes)` admits only small thin little-endian arm64 ALL
  MH_EXECUTE, 128..1MiB, bounded <=128 load commands/64KiB command area,
  bounded non-overlapping file-backed segment ranges; exact macOS
  LC_BUILD_VERSION, single LC_MAIN mapped inside executable __TEXT,__text
  after the commands. Refuses fat, x64/arm64e, other platform, malformed
  lengths/ranges, duplicate main/platform or thread entry. This is **structural
  admission only**, not full dyld validation, malware inspection, Apple
  signing or proof the program runs. Independently implemented from
  [Apple Mach-O loader field definitions](https://github.com/apple-oss-distributions/xnu/blob/main/EXTERNAL_HEADERS/mach-o/loader.h).
- `CheckSignedBundle(canonicalManifest,canonicalPolicy,expectedRevision,keyId,
  signatureHex,payloads)`: external policy and expected current revision must
  come from caller's independently authorized trust configuration, never
  from the candidate manifest. Actual Ed25519 trust validation first (exact
  audience/version floor/revocation/signature), then private copied bounded
  bytes (same exact ordered manifest paths/count/size/SHA), exact canonical
  Info.plist identity to trusted product/manifest release/declared executable
  and arm64 structural admission. macOS arm64 AOT only, <=1MiB combined
  payload, <=32 projected entries, single .app/Contents, no host scan.
- `BuildSignedManifestDmg(volumeName,...)` performs that same admission with
  its own copied bytes and delegates exact digest-bound HFSX/APM/UDIF writer.
  Manifest/policy/revision/key/transcript/raw/image digests; successful
  `publisher_manifest_verified` refers to actual manifest signature and
  admitted payload contents, **not** Apple signing of the DMG or app.
  ExecutionSupported always false; result bytes caller-mutable, reverify
  exact digest before use. Failed result empty, no caller bool/partial output.
  No private signing key, trust-store write/rollback history, installation,
  system registration, automatic launch, code-sign/notarization/stapling or
  generalized Mach-O/plist parser. No macOS x64/WBC product in this profile.

## Actual scoped proof

Exact dependencies public source at `331e0544e730045c7af8b31f2ff3815be87a972d`,
isolated direct-source development adapter. Actual official bundled Apple
Ed compiler public core495e8e7f, SHA256
`13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4`.
Explicit stock0 pure VM/WBC2/2 each in Identity.test.wang (canonical plist,
malformed Mach-O high unsigned field refused without panic). Strict actual
integrator 12 modules/376 functions/65 structs, zero diagnostics.

Tiny benign real stock0 compiled synthetic app (source FixtureApp.wang),
296752 bytes SHA256
`b477180f8324d6e0dbbcd3a4b3b4a661cfc171560e090aa7cd87a2d890e54562`.
Independent `file`/`otool` confirmed arm64 MH_EXECUTE, platform macOS and
LC_MAIN; separate owned source directory build byte-identical with exact
compiler, clean HOME/empty PATH. Never executed app. Public-only six
independent Ed25519 signatures over exact manifest variants in
`integration/SignatureGolden.json` and generated constants. Ephemeral
synthetic test private key deleted, no real signer or private key retained.
Optional explicitly selected maintainer OpenSSL3 generated and verified
all six (system LibreSSL generation unsupported; no dependency in ordinary
Wang build/runtime). Inputs actual compiled app bytes, exact canonical plist,
synthetic marker. Signed hash-correct negative manifests are wrong product
identifier, wrong version, wrong executable entry name, extra XML key and
wrong x64 architecture. All independent signatures valid, yet strict
identity admission refuses them. Wrong manifest signature, modified payload,
revoked key, version floor and stale policy revision also rejected.

Actual final native Mac arm64 packager Mach-O SHA256
`c78184240312581dc6843e261b58019b9a4415b46d532046ebb7357d84a7d120`.
Clean HOME/empty PATH build and runtime, actual all positive/negative
integration assertions. Manifest SHA256
`e30840a06dca162788dfd5786a3e11ce215e91c3aada6cf126db68a781eaefbe`,
policy `1ff31affbdb999a46ed897c6f812569523fdee02ad8f764940c3a30f91b10a7b`,
transcript `23678ea16ac9efc7d0fda68a99b8358669ca65815a88ca48b5812993be812f7c`,
raw `6ab797a55537867d6f1c40b6cc94f709dbfb655fde03e6a9bbdd0b8697559763`,
image `0bc17f5600383d5f027425fd6b91c603d762e8a3c17159a3044b07b1ce49d788`.
Independent macOS hdiutil verify all three CRC regions/master `8301AEBA`
valid, exact owned read-only mount (Writable=false), actual executable byte
SHA identical, independently parsed five exact plist keys and values,
every actual payload and regular file modes 0644/sole entry0755 match,
detached exact returned disk. No execution/installation. Repeat new-only
writer refused AlreadyExists, unchanged image SHA. This is signed manifest
proof and mountable package, not OS signing or managed installation.

## Reproduction

Use exact same pinned root/dmg/trust and this optional child in an ordinary
typed lock owner. Development tests with explicit stock0 on an isolated
exact source adapter. No external generator in ordinary validation.

    CWANG=0 wang check .
    CWANG=0 wang test tests/Identity.test.wang --strict -j1
    CWANG=0 wang test tests/Identity.test.wang --strict --wbc -j1

For synthetic AOT payload, in an owned temporary ordinary package named
fixture, version1.0.0, entry Main.wang, copy exact FixtureApp.wang to Main.wang;
build native arm64 with the exact compiler above. Expected binary hash above;
do not sign arbitrary input. Optional independent public signature check:

    python3 -B integration/GenerateGolden.py --openssl /explicit/openssl3 --binary <exact fixture> --fixture integration/SignatureGolden.json --wang-constants integration/Golden.wang

Only explicit maintainer `--new-fixture` writes a brand-new synthetic
manifest/signature file with freshly generated ephemeral key, no existing
file replacement. No runtime signing. Build `integration/BuildSignedFixture.wang`
with stock0 for Mac arm64 using exact dependencies; run packager only on
the explicit owned synthetic AOT fixture path and new output path. Never
launch mounted executable; mount tests only separately approved exact owned
image at disposable mountpoint and exact detach.

[中文](README-CN.md) | [English API](docs/api/en/index.html) | [中文 API](docs/api/zh-CN/index.html)

### Exact cold signed-package consumer

At public source `8bc789c7e7400430929e6e70ec7f529a6f19cfcb`, fresh named
acquisition selected all four typed rows (installer root, dmg, trust,
dmg/signed), same repository/commit. Lock unchanged SHA256
`ccbb823bf240beae024cba46948f76223424b56fbe1209a6f76deedc2a38fbfa`.
Explicit stock0 strict12/376/65, clean HOME/Git-only PATH for acquisition
custody, actual Mac arm64 cold Mach-O SHA256
`4a4ca7d5e26fd3c5e31318e0683c911ae8167d62e0a2295de3eed583b70bb85f`.
Actual cold native runtime empty PATH passed same positive and all rejection
assertions and produced a byte-identical image
`0bc17f5600383d5f027425fd6b91c603d762e8a3c17159a3044b07b1ce49d788`
to already independently mounted direct-source image; no duplicate mount,
no app execution or install. Deterministic locked API Check 8 entries/6
curated exact direct-source entries, provenance inventory SHA256
`6155f7ecfcf5edba84756957099fdd043ea5c8ce2e11f11981a3d1cca82488fe`.

### Explicit developer temporary launch (separate from package mount proof)

With separately authorized exact known benign synthetic fixture only,
`integration/RunSignedDeveloperFixture.py` verified pinned public fixture
JSON SHA256 `46907b86369c64231fb4289d04a472c97401c5d6f1b09b4c9b801ee9391791b5`,
public test key ID
`51162aa259da72998bf87d89bf2e2f491f964e5f5c409c3f890745882e3e3850`,
all six independent public Ed25519 signatures, exact prior image
`0bc17f5600383d5f027425fd6b91c603d762e8a3c17159a3044b07b1ce49d788`
and exact actual benign Mach-O
`b477180f8324d6e0dbbcd3a4b3b4a661cfc171560e090aa7cd87a2d890e54562`.
Actual independent hdiutil verified all three CRC regions/master again,
read-only mounted owned exact image, compared the three declared payload
bytes/modes, copied only those files into a fresh private temporary app
directory (new-only writes), independently parsed exact five Info.plist
keys/identity, detached the exact returned device. Then directly invoked
only exact copied marker entry in own temporary cwd/HOME with empty PATH,
3s timeout, exit0, stdout exactly `wang-signed-dmg-synthetic-marker\n`
and empty stderr. Original image and executable hashes unchanged, developer
temp removed. No LaunchServices/open, system registration, install,
shortcuts, user app, user keys or OS signing/notarization.
Prior mount-only gates intentionally never launched an app; this is
separately scoped actual developer fixture execution, **not a managed
installation/update/repair/uninstall or OS trust assessment**. The maintainer
script pins all identities, refuses arbitrary images/binaries, requires
explicit `--execute-known-marker` and stock0 environment. Independent OS
tools/explicit OpenSSL3 are fixture validation only, not default build
dependencies.
