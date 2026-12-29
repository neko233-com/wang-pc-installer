---
name: wang-pc-installer
description: Build and inspect bounded Windows/macOS installer manifests and pure ownership-aware dry-run plans; distinguish verified execution from planning.
---
# Wang PC installer
- Read README, PLAN and exact generated EN/ZH API. Windows MSI/macOS DMG only, current manifest/planner exists but neither real package nor execution does.
- `BuildUserManifest` defaults user; explicit `BuildManifest` scope system is not privilege. `ParseCanonicalManifest` and `IsManifestShape` check exact canonical shape, `CompareVersions` returns -2 invalid; `MatchSmallPayload` verifies actual bytes ≤1MiB, no streaming file claim.
- `PrepareEd25519Transcript`: trusted expected public key raw32 hex, keyId SHA256 raw key, signature raw64 hex, exact domain transcript. ShapeOk never verification, current unsupported_verifier. No caller trust bool or fallback. Never apply until real trusted signature/receipt/provider exists.
- `PlanInstaller` install/repair/update/uninstall uses exact receipt revision plus complete old/new observation set. No adoption of unowned file, no deletion of modified data, no scan/path side effects. Conflict blocks whole plan. Conditional rollback action requires held prior generation and future durable executor; not actual recovery. `PlanJson` informational exact int64 decimal strings; DryRun=true and ExecutionSupported=false. AOT stop/restart metadata, WBC ABI/schema equality not actual activation.
- Reproduce explicit `CWANG=0 wang check .`, affected Planner.test and Golden.test VM/WBC; optional independent Python golden and JSON probe, not runtime dependency. Exact scoped6/6 each and stock Linux amd64 target pure native actual, no Windows/macOS installer behavior signed off. No actual user file or package writes.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->
