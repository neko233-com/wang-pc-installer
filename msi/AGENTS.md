# wang-pc-installer-msi

Read `.agents/skills/wang-pc-installer-msi/SKILL.md` for exact typed plan, CAB, WMSI1/2 and separate maintainer proof boundaries. Pure authoring plan and CAB are not executable MSI; physical Windows COM/NTFS reference is not Wang-native provider acceptance. Never install synthetic fixtures, use production identities, change user files/registry or reboot. Use explicit stock0; independent maintainer Python/libarchive/COM/PInvoke are not user build/runtime dependencies. Preserve root signed custody and separate owners; do not alter root files without coordination.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `Msi`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
