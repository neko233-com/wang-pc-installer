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

### Signed realistic GUI layout admission (not package publication)

`PrepareSignedHfsx16(volumeName,canonicalManifest,anchorCanonical,
expectedAnchorSha256,expectedRevision,keyId,signatureHex)` verifies actual
Ed25519 against the independently provisioned expected trust anchor, revision
and publisher policy (audience, minimum version, key status). Anchor canonical
text and digest must match; a matching caller-supplied local anchor alone
does not establish independently protected authority. macOS arm64 user AOT
only. Rebuild exact HFSX16 layout from the **same** canonical signed manifest,
<=12MiB declared payload and <=32 projected entries. Require canonical Info.plist
declaration (exact canonical bytes' size and SHA) and entry bounds. No file
reads in this method.

`CheckSignedHfsx16` repeats all verification, checks exact ordered source
path count, reads only canonical Info.plist bytes and at most 65,568 bytes of
the actual held Mach-O entry, with exact held file size before/after and close.
Thin arm64 MH_EXECUTE/load-command/platform/LC_MAIN and section bounds are
checked against full declared actual file size; no dyld or OS code-sign check.
The prior small `IsMacArm64Executable` public cap1MiB is unchanged. Entry
prefix digest is **not** full entry SHA; resource files are deliberately
unread. A valid signature over a wrong resource declaration can pass this
metadata-only check but cannot authorize a package: `WholePayloadVerified`,
`PublicationSupported`, `ExecutionSupported` and `ProtectedCommitSupported`
remain false. No snapshot guarantee for same-size later mutation. Future
writer must reverify every payload's full SHA and exact immutable output,
and protected authority independently. The plan is not itself a signed
artifact/installed app or trusted rollback anchor.

Independent maintainer `integration/GenerateLargeGolden.py` verifies exact
existing OFL font/license and prior benign synthetic AOT app bytes, creates
five public signature variants only with explicit new-fixture ephemeral
synthetic key (deleted), and independently validates five public signatures
and three provisioned canonical anchor digests. Public data in
`LargeSignatureGolden.json` and `LargeGolden.wang`, no private key or font
copy. Valid manifest same exact prior 16MiB recipe
`b2d6e007382835a6eedde23bdfa11cf5d7dbfa5c43fad5aeb0519a7ee6668ed5`,
layout `168f4a23e9f9ec1a567656843b996ce36370ac9c7f86b59ec104d18aef819e09`,
payload10,860,788 / raw16,809,984 / image16,814,167 bytes.
Independent anchor SHA `99ec66cedf8741c4dd1fa3fb1ac8410be034338c13a9772868ba1f33147c838d`,
transcript `f9caf250a7026947e21ab911434c9b9fee871a369636b792f93e8fc635680ede`.

Actual Mac arm64 stock0 `integration/CheckLargeSigned.wang` strict12 modules /
430 functions / 83 structs, frozen compiler SHA256
`13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4`,
probe Mach-O `a80ad769f4c2bc14d04c89b28d0ac239a586a55ce4c8d521814ceabeda8b8ff0`.
Clean HOME/empty PATH from already-authorized project root, actual held
364-byte canonical Info and exact real 296752-byte benign AOT entry's
65568-byte prefix SHA256
`56020af789acd734b80043bf973c32f7e36ae5cd7cf7dc84761173da8b0a5e5b`.
Five targeted native negative cases: same-size wrong Info, valid signed
wrong architecture, valid signed wrong entry size, missing entry, wrong
path count. Signed wrong resource SHA demonstrated metadata-only acceptance
even when resource paths absent; authority flags false. Wrong anchor digest/
revision, policy floor/audience, mismatched signature, unsigned altered
resource, signed bad Info declaration and bad layout rejected in scoped
VM/WBC2/2 each; affected original identity2/2 each. Tiny owned metadata and
malformed synthetic app copies removed; no resource bytes read in native
metadata check, no large image, app execution, OS signing or install.

### Actual full signed GUI artifact stream (ordinary Mac new-only publication)

Requires public Wang core
`3f3aa8251f4b3e7d12450ec7fe82bc0de60fe297` incremental SHA and ordinary
cooperating Mac writer, exact frozen stock0 compiler SHA256
`b0b70e536c15cfb93a9718e68f0fd65470ee0edc696f9b744ae5f0246e9d0c5e`.
`VerifySignedHfsx16Stream` re-verifies independent expected anchor/revision,
publisher signature and layout, binds canonical Info and actual emitted
Mach-O prefix hash to held metadata admission, then hashes each declared
file over the exact cursor-emitted bytes (including empty-file declared
SHA), no complete payload/image allocation. Separate incremental raw and
image SHA states, computed raw/volume CRC and canonical tail, mandatory
independently expected image digest. Any wrong file digest or image digest
fails closed. No image emitted to disk in Verify. The prior
`PrepareSignedHfsx16`/ `CheckSignedHfsx16` metadata-only flags remain false.

`PublishSignedHfsx16StreamNew` uses the same complete integrity checks and
ordinary **cooperating owner-private Mac arm64 directory** held writer,
one new-only artifact. Expected image digest must match before commit;
existing destination is refused. Explicit cleanup attempts on any
precommit failure, but an uncooperative same-UID mutation/unknown cleanup
can leave a stage: do not infer cleanup or delete unknown leaves from
a failure receipt. No replay, abort or delete after the commit attempt;
inspect commit/visibility/path/warning separately. On success
`WholePayloadVerified=true`, exact image/raw SHA, committed/known/stable
true, **durable=false**, ExecutionSupported/ProtectedCommitSupported=false.
This is manifest-publisher trust + exact artifact integrity, **not OS
code signing, notarization, system installation, app execution or protected
monotonic activation**. No hostile same-UID guarantee; independent consumer
reverify expected digest before use. Existing strict anonymous Linux writer
is not substituted for this Mac profile.

Actual stock0 native Mac arm64 `integration/PublishLargeSigned.wang`,
strict12 modules/441 functions/85 structs, Mach-O SHA256
`110363691d8d52e676f7b59a91843e2ae59175c2acbdf977940a5f9142382433`.
Clean HOME / empty PATH, already-authorized common project root-relative
read inputs, exact tiny owned Info and reconstructed synthetic app,
existing pinned 10,559,284-byte public font and 4,388-byte OFL unchanged.
Run with five ordered arguments after mode `verify` or `publish`:
Info, app, font, license, exact new destination in owned 0700 directory.
Actual verify mode passed full stream, signed wrong font SHA and wrong
expected image refusal, no file output. Actual publish mode produced **one**
16,814,167-byte DMG, no overwrite, repeated destination refused, no
residual uncommitted stage, all four independent input SHA before/after
unchanged. Raw SHA256
`933640c0e68986f2e99f72e114dd5519931260d31b3d5781895d9af7dc47d85c`;
independently verified actual image SHA256
`4f56826a54f69e9a2d5fbc09e804390bab0f70602fff1768d79e4612d68a3466`
equals previous full virtual oracle. Manifest/anchor/layout exact as prior
signed metadata check. Native receipt committed=true, visibilityKnown=true,
pathStable=true, durable=false, warning DurabilityUnconfirmed.
Independent file streaming SHA/region CRC/plist/koly verify of actual
file, raw CRC3db5fc58, region7101098c/66ac5588/6bf8130a, master e4508472;
optional OS maintainer `hdiutil verify` confirmed all four CRC, image format
UDRO. One read-only/nobrowse/noautoopen mount of exact owned image verified
all four actual file byte digests and modes (sole AOT entry0755, all other
files0644, directories0755), then exact returned device detached. Image SHA
unchanged and exact owned output + two tiny staged inputs cleaned. No app
launch, OS signing, registration or installation. No second image written.
Reproducible standalone independent read-only checker
`integration/VerifyPublishedLargeImage.py --image /exact/known/fixture.dmg`
checks same pinned hashes/CRC/region layout; does not mount or write.
Scoped VM/WBC preflight1/1 each refused wrong expected shape, anchor,
signature and source scope before attempted publication; no interpreted
large stream or unmanaged target claim.
