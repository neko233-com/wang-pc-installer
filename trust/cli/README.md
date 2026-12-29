# wang-pc-installer-preview

Optional executable/Agent CLI using exact installer + trust same-repo
dependencies. Root wang-pc-installer remains shape-only/read-only; this
child verifies real signatures and invokes pure StageOnly, GenerationPlan,
ActivationIntent and RecoveryAssessment. No user C compiler/library/archive,
explicit official stock CWANG=0; current actual Mac arm64 stock native.
This is **preview only**, not a managed installer or protected store.

## Commands and JSON contract

One JSON object on stdout, stable exit:

| Exit | Meaning |
|---|---|
| 0 | Preview or recognized classification calculated, **not** execution permission. Split-floor or out-of-order recovery can be recognized and still blocked. |
| 2 | Usage, missing/duplicate/invalid/oversized option or unsupported command. |
| 3 | Canonical input/read/digest/signature/policy/ownership/recovery refusal. |
| 4 | Explicit dry-run missing, execution attempted or verifier unavailable. |

All output has schema wang-installer-preview/1, ok, error, command,
dryRun=true, independentAuthorityRequired=true, and
executionSupported=false, protectedCommitSupported=false,
protectedAuthorityVerified=false, physicalStageVerified=false,
actionsPerformed=false, launchAllowed=false. No caller-provided trust
boolean. Expected digests/revisions must come from independently protected
authority; hashing the same untrusted input does not establish authority.
CLI verifies canonical equality/signatures and computes intent only. It
does not protect authority or physical files, read actual running process
state, stage bytes, stop/start, execute, install, update, uninstall, grant
privileges, write receipts or CAS. Observations are supplied pure planning
information, not actual file ownership proof; output includes exact
observation file SHA as an audit identifier.

Strict named options, arbitrary option order, each value immediately after
its option. Mandatory --dry-run, no duplicate/unknown/empty options.
Maximum 40 args, 4096 characters each, explicit path within current
existing Wang read grants; held non-follow regular file, size before/after,
valid UTF8, cap candidate196608, receipt196736, observations524288,
anchor/floor record9000, intent2048 bytes. No unbounded read, path scan or
partial input; held read is not an immutable same-size snapshot. Expected
SHA and signature checks remain essential. JSON output cap512KiB. Exact
int64 revisions represented decimal strings.

Common plan command (stage-preview/generation-preview/intent-preview):

    wang-pc-installer-preview stage-preview --dry-run \
      --operation update --receipt prior.receipt \
      --expected-receipt-sha256 <independent-expected-receipt-sha> \
      --expected-revision <independent-expected-revision> \
      --anchor current.anchor --expected-anchor-sha256 <independent-anchor-sha> \
      --observations current.observations --candidate candidate.manifest \
      --key-id <public-key-id> --signature-hex <public-signature>

- stage-preview: install/repair/update; actual candidate signature against
  prior current policy. Returns exact proposed new generation, proposed
  active receipt canonical/SHA/revision (preview only), stage/floor advance
  flags, step intent and plan digest. Newer candidate can stage-preview
  above floor, never activate.
- generation-preview: install/repair/update/uninstall; activation
  preview requires equal signed protected floor for changed release.
  Returns exact receipt preview, root plan digest, steps, stop/restart/
  retention/rollback intent and support flags. Uninstall requires no
  candidate/key/signature options; existing independently expected
  receipt/audience and ownership observations only. No-op no steps.
- intent-preview: same common args for install/repair/update plus
  --target-key-id HEX --target-signature-hex HEX and
  --floor-record PATH when real signed floor advance required.
  Output exact prior/target anchor and receipt digests, optional inactive
  receipt, canonical activation intent/SHA and generation/plan hashes.
  Save/protect intent only through future separately-authorized provider,
  not this CLI.
- recovery-preview: strict exact independent expected intent, observed
  authority anchor and receipt digests. Optional reported stage manifest
  SHA diagnostic only; reverify always, replay false.

    wang-pc-installer-preview recovery-preview --dry-run \
      --intent previous.intent --expected-intent-sha256 <independent-intent-sha> \
      --observed-anchor observed.anchor --expected-observed-anchor-sha256 <independent-observed-anchor-sha> \
      --observed-receipt observed.receipt --expected-observed-receipt-sha256 <independent-observed-receipt-sha> \
      --observed-stage-manifest-sha256 <reported-stage-manifest-sha>

Recognized recovery status includes prior/staged/split-floor/split-activation/
inactive/target; ok=true means valid classification only. Below-floor old
receipt must not launch; combined or independently protected inactive/new
intent reconciliation required. No automatic rollback, execution, replay,
cleanup or managed write. Unknown state/digest refused. See trust child
docs and proposed ProtectedAnchorProvider (unimplemented).

PreviewCommand(args:[string])->PreviewResult returns one JSON string and
exit code without printing; executable wrapper prints it. No required shell
or separate helper runtime. Help is JSON. Signature hex/key ID are public
fixture or publisher metadata, never a signing private key.

## Actual proof and development

Exact same-repo dependencies public at source
f62cb596c6a9770ae35804e62be054808c41e38e, isolated direct-source adapter,
official core495e8e7f compiler SHA
13d2b4c4cded37d5eb0b22e5f315c7496b8c3f7ef8d158d824357cf8a46dfec4.
Strict package7 modules/262 functions/49 structs, zero diagnostics.
Pure syntax VM/WBC2/2 each; early imported native main made WBC unresolved
(0 executed, not counted); final separated pure preview module passes.
Actual stock0 native Mac arm64 CLI, empty PATH/clean HOME build and runtime,
Mach-O SHA256
1c639436e19f0a76bd3b450cab8c8dfc3ad40316583d0ff5f41f3f3c510938c1.
Independent optional Python harness38/38, public synthetic v1/v2/floor
fixture, exact JSON schema/flags/exit statuses, arbitrary order and invalid
flag/duplicate/missing option/digest/signature/revision, missing/symlink/
invalid UTF8 input and oversize argument, valid stage above floor, no-op/
repair/update/install/uninstall, signed combined intent and every recognized/
refused recovery case. Input file paths with spaces. Before and after
**each invocation** exact complete owned fixture tree snapshots unchanged.
Harness owns synthetic files and writes returned canonical intent text only
as test input between invocations; CLI performs no write or action.
No Linux installer, Windows native or protected provider claim here.
Native verifier availability per exact target compiler; do not use hosted
fallback or imply all targets tested.

    CWANG=0 wang check .
    CWANG=0 wang test tests/PreviewSyntax.test.wang --strict -j1
    CWANG=0 wang test tests/PreviewSyntax.test.wang --strict --wbc -j1
    CWANG=0 wang build . --target aarch64-apple-darwin -o <new output>

Use exact same-repo root/trust installed lock in ordinary CLI package checkout;
external Git explicitly permitted for dependency acquisition/custody. No user
external compiler/archive. Optional maintainer harness takes exact reviewed
binary and SHA:

    CWANG=0 python3 -B integration/VerifyPreview.py --binary <binary> --sha256 <exact hash>

No external Python runtime in built CLI. Read [trust](../README.md) and root
installer PLAN for unsupported actual lifecycle, no real protected store.

[中文](README-CN.md) | [English API](docs/api/en/index.html) | [中文 API](docs/api/zh-CN/index.html)

Optional sibling wrappers in scripts/ (sh, PowerShell, CMD) call only the exact reviewed executable in their directory, preserve arguments/exit code, no implicit provider or privilege changes. Actual Mac sh wrapper in an owned path with spaces, SHA 9bd97f8042a71083965c8aa88c0cd6a4127f74412090d57e89fb6d5a4c487d91, sibling exact native hash, help+valid signed stage smoke2/2 and unchanged input tree. sh syntax and actual PS1 parser PASS; CMD static and Windows wrapper execution not claimed. No shell required when using binary.

### Actual cold typed consumer

Public source 258cce7c0090bc4d2c5d6cfb70e81fb4e75e7008: fresh named preview
child acquisition selected exact same-commit installer/trust/preview (3
typed v3 rows), lock unchanged SHA256
ac9aaa357c190c093fe46ade8946997c5584dc74a878f26250d00f4c42c8292b.
Ordinary owner entry imports preview and calls its PreviewCommand with
Os.Args; explicit stock0 strict8/263/49, clean HOME and Git-only PATH for
package custody, actual Mac arm64 cold Mach-O SHA256
70dc91348d195d7bd39e8c7531da53ad634aece6f2cfbda16c562418cab4f91c.
Actual external JSON harness38/38 with empty PATH/owned HOME and unchanged
all per-invocation input snapshots, same pure preview/blocked behavior.
Locked API 2/2 exact direct entries, deterministic Check provenance
inventory SHA256 d60168358349cfe6fdb13ab51a5a0dafad7167abbbaf28ee1a2febc4bf7f5f35.
No managed action, user store, actual installation or protected authority.

### Windows stock provider capacity gate (actual refusal)

One exact crossbuild of the same cold typed preview consumer/unchanged lock
ac9aaa357c190c093fe46ade8946997c5584dc74a878f26250d00f4c42c8292b, with
official combined compiler public core a48710b2 SHA256
7d2766141bcb6353d5dfadce1af2f548d116951f08c81c26c629f91aa5345831,
explicit CWANG=0, clean HOME/Git-only PATH, target x86_64-pc-windows-msvc,
actually refused exit1:
"stock Windows Ed25519 PE: fixed user slot capacity exceeded".
No output directory, PE or COFF emitted. No Wine execution, physical Windows
transfer, external/hosted fallback, or Windows wrapper actual execution.
The fixed Ed-only provider has 65536-byte RX/RO/RW slots (RX 16 bytes
reserved before alignment, 65520 effective), and capacity rejection occurs
before validation of its narrow 17 runtime exports. Scalable independent
section raw/virtual placement/relocations and supported full runtime exports
are required; do not assume capacity alone resolves FS/JSON/containers.
Existing Mac cold object text124036/const61291/data13383 bytes is a distinct
ABI and not a Windows COFF sizing measurement. Windows preview remains
unsupported at this exact build; Mac actual preview unchanged. No repeat
identical build.

### Machine-readable Agent command schema

Executable command schema (or --schema) returns one deterministic JSON object
with contract wang-installer-preview/schema/1, status schema_only and the same
explicit no-action/authority flags, no inputs or signature required for pure
discovery. Invoke alone; unexpected options refused. Preview commands still
require explicit --dry-run. The four command objects list exact name,
supported operation values (empty for recovery), result type and options
derived from the **same accepted-option table used by the parser**. Each
option has name, kind, required and requiredWhen, plus conditional
forbiddenWhen, exact hexChars or maxInputBytes when applicable. Candidate/
key/signature forbidden for generation-preview uninstall, floor-record
required only for signed floor advance and forbidden otherwise, reported
stage SHA optional diagnostic only. Target signature required on intent.
Schema includes argument/input/JSON caps and exit code meanings. It is a
machine-readable preview command contract, not a generic argv executor,
provider or authority. GUI/Agent may generate args from it, but must
independently supply expected digests, never run actions on a schema result.

Actual affected final stock0 source strict7/266/49, pure VM/WBC3/3 each,
native Mac arm64 SHA256
510faa700ccb6320c6b3003457016c5d699f4c850293551bf0830109f680940b,
same clean HOME/empty PATH verified compiler above. Independent external
JSON harness41/41 including both schema aliases, byte-identical repeated
schema output, exact operation/options/conditions/limits, unexpected schema
flag refusal and all previous preview paths after parser table refactor.
Every invocation leaves exact fixture tree unchanged. Previous typed cold
and wrapper receipts are their exact prior binaries; no new cold or
Windows runtime claim in this schema-only phase.

    wang-pc-installer-preview schema
    wang-pc-installer-preview --schema
