# Protected anchor and held cache provider: proposed, not implemented

The current library has exact pure signed transition/journal verification
and an actual new-only cache/readback receipt, but **ProtectedCommitSupported=false**.
A verified journal relative to an independently expected anchor is not itself
a protected anchor store. Two different authorities and failure models are
required; no generic path-based overwrite/CAS can close them.

## Threat model

- Existing current Wang read/write/traverse grants are necessary but not
  sufficient for protected persistence. Current private held-byte reader
  proves the same regular descriptor's owner/mode/ACL at observations;
  current exclusive new-only file writer prevents ordinary occupied
  replacement and publishes complete visible bytes but does not guarantee
  directory power-loss durability or hostile ancestor replacement.
- Cache provider initially excludes hostile mutation by the same effective
  UID or privileged administrator, remote/unrecognized volumes and namespace
  changes outside its held-directory contract. POSIX directory handles do not
  prevent rename by a sufficiently authorized actor. Postcheck path identity
  is not an unconditional sandbox pathname guarantee.
- An independently protected monotonic anchor must be controlled by a
  separate authority from mutable local cache files. Local permissions,
  advisory locks, MACs over local files, OS-encrypted blobs, and ordinary
  keychains alone do not prove replay resistance against an attacker who
  restores both state and history. Do not market privileged rollback
  protection without a separately verified authority and threat model.

## Proposed compiler-owned typed cache operations, stock0

Use a typed opaque handle registry with current root/grant epoch and exact
argument/result layouts; no generic native string opcode, raw public path
escape or external C toolchain. No implicit creation/chmod/new grants.

1. `OpenPrivateJournalDirectory(path,expectedDirectoryIdentity)` opens
   only an existing explicitly authorized scoped directory. POSIX: walk
   nofollow directory descriptors within held grant root, verify euid-owned
   private mode0700, no detected extended ACL and recognized local storage,
   compare exact dev/inode identities on admission/revalidation. Windows:
   local NTFS directory/ancestry held without delete sharing, exact owner SID
   and explicit private DACL policy, reject reparse/unknown/inherited broad
   ACL and unsupported volumes. No path-only stat proof. Return typed
   rejection or handle, not permission escalation. Platforms where strict
   admission cannot be established fail Unsupported.
2. `PublishJournalRecordNew(handle,leaf,expectedRecordSha256,bytes)`
   accepts only canonical single revision leaf and <=9000 bytes, exact
   digest. Stage a new regular private file/held identity, new-only publish
   with no replacement, no copy/delete or ordinary overwriting fallback.
   Reject existing occupants even if bytes happen to match; separate exact
   private readback can reconcile a prior attempt. Maintain same held
   directory, recheck current grants and identities. Staged-file flush and
   directory metadata flush must be verified per supported filesystem/OS.
   If the OS cannot provide a durability guarantee, report visible vs
   durable separately; never infer durability from close.
3. `ReadJournalRecord(handle,leaf,max)` same held private directory,
   relative nofollow regular single-link file and owner/ACL/size/digest
   checks. Bounded complete copy, no traversal or hidden symlink lookup,
   no partial. This does not infer immutable version against an admitted
   same-user in-place writer.
4. `ClosePrivateJournalDirectory(handle)` closes owned token even after
   grant revoke. Handles invalidated on root change; no stale ID reuse.

All proposed result types must distinguish
`Conflict`, `Unsupported`, `PermissionDenied`, `Committed`,
`VisibleButNotDurable`, `PathChangedAfterVisibility`,
`VisibilityUnknown` and success, with exact nonnegative accepted bytes and
record digest. Never retry or delete a potentially visible record after an
ambiguous outcome. Directory/path durability and stability are independent
flags, not buried under a boolean true.

Linux current anonymous held-writer foundation is not direct macOS/Windows
proof. POSIX name-relative link/rename admission cannot guarantee against
a same-UID hostile actor who ignores advisory locks; do not add a generic
compare-and-overwrite fallback. Windows same-parent held source no-replace
rename has a narrower existing proof, not a durable directory state CAS.

## Independently trusted anchor authority, proposed separate interface

The cache may store signed immutable records but cannot advance trust by
itself. Provider must implement actual durable linearizable monotonic
compare-and-exchange on the active anchor, scoped to explicit
product/target/scope/artifact and provisioned authority identity:

- `ReadProtectedAnchor(authorityId,audience)` returns exact current
  canonical revision/policy/head/anchor digest, not a user-supplied boolean.
  Missing store is not permission to bootstrap from candidate files.
  Explicit independently authorized provisioning only.
- `CompareExchangeProtectedAnchor(authorityId,audience,expectedAnchorHash,
  signedRecord,expectedNextAnchorHash)` revalidates the current protected
  state and signed transition under the provider's own contract, exact
  old digest/version, no decrease of policy floor/revocations, durable
  atomic one-winner revision advance, exact resulting anchor. A stale
  submitter cannot replace a newer anchor. Provider should retain/recover
  the exact record or trustworthy receipt after commit. No silent recreation
  of missing entries, reset, deletion, rollback, or implicit fallback.
- Backing authority may be a separately operated transactional monotonic
  service, or an OS/hardware provider with actual proven protection and
  compare-exchange semantics. Offline deployment cannot claim rollback
  resistance to an attacker able to reset both local files and local
  protected state. Remote authority requires its own TLS identity and
  availability policy, not a hidden remote dependency.

Apple [TN3137](https://developer.apple.com/documentation/technotes/tn3137-on-mac-keychains)
describes data-protection keychain access groups deriving from code-signing
entitlements; file-based keychain ACLs are different. The documented
[SecItemUpdate](https://developer.apple.com/documentation/security/secitemupdate%28_%3A_%3A%29)
modifies matched items but is not, by itself, a documented monotonic,
power-loss durable compare-and-exchange contract. Keychain access groups,
ACL protection and same-anchor atomic update must be verified with
disposable own item/storage under an authenticated stable app identity
before proposing a production provider. No current keychain write, user
prompt, credentials or registration. Windows DPAPI/ACLs similarly do not
alone provide a monotonic anchor.

## Commit ordering (future, not currently supported)

1. Read externally protected anchor. Prepare exact signed transition and
   next anchor; verify all file identities and expected receipt.
2. Publish exact immutable journal cache entry new-only; insist on known
   durable status or stop. An orphan cache record before CAS cannot authorize
   a new anchor; keep/reconcile only by exact signed contents.
3. CAS protected anchor with the exact expected predecessor and signed
   record. No implicit retry on ambiguous response; reread authoritative
   state. Cache collision is not proof of anchor commit.
4. Reconstruct/recover exact journal relative to authoritative final anchor.
   If record missing, stale, forked, mismatched or authority unavailable,
   fail closed; do not silently use older state.
5. Active application receipt/generation CAS is a separate future
   transaction with its own durable authority. No application install or
   rollback follows merely from successful trust-anchor transition.

## Required proof before enabling any production persistence

Real tiny disposable fixtures on actual target host with no external C tool,
ordinary user, exact frozen source/compiler. Reject symlink/junction/reparse,
foreign owner/mode/ACL, changed grant/root, stale handle, wrong leaf,
occupied and competing different records, held-path movement and unsupported
storage. Verify file and directory flush semantics and no overwrite, exact
postvisibility receipts and crash injection around every step. Two processes
racing the same protected revision must give one winner, stale CAS refusal
and recoverable exact anchor; test journal/anchor fork/truncation/replay,
independent rollback protection threat model and wrong audience/provider.
No approval-by-fixture, link-only, advisory lock or same-process simulation.
No actual user installation until protected anchor, generation transaction,
OS package trust and platform lifecycle gates independently pass.

## 中文边界

这是建议的编译器自带类型化接口，不是已实现 API。私有持有目录及仅新建缓存与独立受信
单调CAS锚是不同权威。缓存上限9KB、精确摘要与文件身份、权限/ACL/当前授权、目标不覆盖、
可见性与持久性分开；不支持时拒绝，未知结果不重试或删除。POSIX目录句柄不能保证恶意
同UID/特权路径不移动。独立保护锚要求真实原子单调CAS、受众与前锚验证、防双重提交、
可恢复式回执；本地日志/ACL/Keychain/DPAPI本身不能防同时回滚日志及锚。现阶段没有实际
保护状态写入、系统密钥库写入或托管安装。ProtectedCommitSupported=false。

Implemented pure StageOnly/ActivationIntent/RecoveryAssessment model (see README), not protected provider. Combined CAS must atomically advance exact anchor and active receipt under one independently protected intent after physical candidate stage verification. If independent authorities cannot combine, commit exact protected inactive receipt first and retain old generation; after floor advance, create a new signed intent from absent current revision, never replay old target. Obsolete stage ID/receipt cannot be reused by guesswork. In split-floor crash, below-floor prior receipt is not launch authority; exact inactive proposal or combined reconciliation only. Reported stage digest is diagnostic, reverify physical files before any hypothetical launch.
