# wang-pc-installer acceptance plan

Stock WPCI v1 raw pack and explicit inspect now use the Wang filesystem, binary and digest APIs. Setup pure tests pass 13/13 VM and native on Apple ARM64. Windows x64 PE cross-linked. No Windows execution, protected installation or rollback evidence.

- [x] Pure canonical versioned manifest, bounded paths/hash/size and exact parse, per-user default and explicit system scope.
- [x] Exact Ed25519 envelope/transcript shape only; verifier explicitly unavailable, no apply or fake trust.
- [x] Pure dry-run operation/revision/observable-state admission and deterministic JSON/digest with conditional rollback intent; no unowned-file adoption or implicit mutation.
- [x] Stock explicit0 VM/WBC6/6 each and actual tiny Linux amd64 pure JSON guest; Linux installer unsupported.
- [x] Separate trust child official compiler-shipped stock0 Ed25519 verification with actual VM/WBC/Linux amd64 valid/tampered/wrong signer/audience/revocation/version tests. Root shape-only remains.
- [x] Actual stock0 Mac arm64 cold native installer trust verifier (official bundled Ed provider, existing exact synthetic signature and negatives).
- [x] Pure signed policy journal: independently protected expected anchor match, exact predecessor/revision/floor/revocation and old/new rotation signatures; actual stock0 Mac private new-only cache collision/readback, no protected commit.
- [ ] Native Win64/macOS x64 installer trust acceptance and independently protected durable trust store/monotonic CAS (ProtectedCommitSupported=false); no actual apply.
- [x] Pure signed immutable user-AOT generation dry-run: exact expected anchor/receipt, current signed candidate/floor, exclusive complete stage/verification/receipt CAS intent, no-op/repair/update/uninstall, no implicit rollback. Actual stock0 Mac pure cases only.
- [x] Signed StageOnly before floor and pure combined activation intent/recovery classifier for prior/staged/split/inactive/target states; new intent after inactive, no below-floor launch/replay. Actual stock0 Mac pure tests, no actual crash/store.
- [ ] Safe held-source/staged-generation file transaction + durable rollback journal; no overwrite or deletion of user data, interrupted/occupied/modified/permission cases.
- [x] Read-only CLI exact bounded input, JSON/exit status, explicit dry-run and optional CMD/PS1/sh wrappers; actual VM19/19 and Linux amd64 guest20/20 (sh); Win link-only and Windows wrappers static; actual scalable Apple stock Mac arm64 CLI20/20, capacity gap closed for this CLI. No apply.
- [x] Optional signed Agent preview CLI stage/generation/intent/recovery, strict dry-run JSON/exit and explicit false authority/action flags; actual Mac stock0 38/38 unchanged inputs, optional sh/PS1/CMD.
- [ ] Human interactive mode, actual Windows CLI and full native executable packaging once stock provider supports full program. No mandatory shell for binary.
- [x] MSI child bounded CAB and typed MSI table planning, separately scoped pure/native fixture proofs and actual Windows Installer COM database authoring/readback (not install).
- [ ] Windows MSI actual database + embedded cabinet, reviewed disposable fixture IDs and per-user/system context; no WiX. Actual standard-user native Win64 install, repair, upgrade, downgrade denial, uninstall preserves data; no auto reboot.
- [x] DMG child genuine bounded raw APM UDIF writer, actual Mac OS verify+readonly mounted own synthetic .app bytes/permissions and detach; raw HFS optional maintainer input fixture only.
- [x] Pure bounded HFSX v5/APM filesystem and own synthetic .app authoring; actual stock0 Mac native, independent read-only fsck/mount exact bytes/modes and detach. No external filesystem generator.
- [x] Optional signed DMG child actual publisher signature, canonical app identity and real synthetic Mac arm64 AOT native stock0 package, hash-correct conflicting signed negatives, read-only mount and detach; no execution/OS signing/install.
- [x] Separate exact benign signed AOT developer temporary copy/direct marker launch after readonly verification and detach; cleanup, no system registration or install.
- [ ] Managed app copy lifecycle with receipt; actual native macOS repair/remove/update; broader filesystem and no hidden host tool dependency.
- [ ] Publisher signature, OS code-signing/notarization/stapling and signed secure update acquisition separate; AOT immutable restart and compatible WBC activation through protected runtime with actual verified ABI/schema/signature.
- [ ] Full frozen Windows and Mac acceptance from exact compiler/dependencies, transaction fault injection and scoped disposable samples. No Linux installer, real user migration or unsupported target claim.

- [x] Realistic GUI-sized fixed 16MiB HFSX/APM streaming recipe and bounded UDIF tail, actual existing font/OFL held-window verification; no large image/output or managed install.
- [x] Generic incremental SHA and ordinary cooperating Mac held streaming new-only publishing for large signed GUI DMG: one actual 16.814MB image, independent readonly verify/detach, no managed installation.
- [ ] Windows MSI large signed held-stream publication and actual managed lifecycle; independently protected trust/activation and OS signing separate.

- [x] Canonical source migration on actual CWANG=0 b7c9c8a64b3e59d69c2d40139d49d520bb4056db38e4ac94c7d5b29cd414964b: 62 Wang source files and five dependency manifests (exact Git coordinates unchanged); 2,019 parsed qualifier/import spans, eight same-source local checked graphs preserve symbols and typed IR. 70/70 direct strict source checks including two test-only owner-copy helpers, 33 unique selected primary VM tests across eight packages including original signature/custody/golden assertions. No new platform/native/installation claim; no signed artifact changed.
