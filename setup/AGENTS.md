# wang-pc-installer setup (experimental)
Read `.agents/skills/wang-pc-installer-setup/SKILL.md`. Preserve the root policy, English-first code and bilingual usage. This child is currently explicit pack/inspect and read-only help/version only. Install/uninstall must fail closed with OwnershipAuthorityUnavailable before mutation; an unsigned v1 receipt is not ownership authority. Do not activate dormant legacy installation/uninstallation, registry changes, launch, temp cleanup, overwrites or deletion. The optional signed child is a separate read-only preview, not authority to execute. No real user setup actions or generated binaries; only affected pure synthetic checks.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `Setup`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
