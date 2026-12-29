# wang-pc-installer

English-first source; bilingual API and usage docs. Read `.agents/skills/wang-pc-installer/SKILL.md`. Main only, exact scoped tests and stable public normal pushes; no big artifacts or user installation. Pure plan is not execution or verified trust. No WiX. Windows x64 MSI and macOS arm64/x64 DMG only. Preserve unrelated files and signed/owned custody; no automatic reboot or downgrade, no actual user migration. Never claim an MSI/DMG artifact before real OS validation.

Exception: `setup/` is a separate, actually validated Windows x64 per-user single-file setup engine (`wang-pc-installer-setup.exe`): unsigned, no admin, HKCU only, XPRESS payload, `pack`/`install`/`uninstall`/`inspect`. See `setup/README.md`. Its build output is ignored under `setup/build/`.

<!-- wang-cwang-policy:v2 -->
## Native dependency policy

- Default validation and final acceptance for every official Wang library/feature, including optional TLS, H2, H3 and QUIC, require explicit `CWANG=0` with compiler-shipped verified target providers. No user-installed external archive, native library or C toolchain for official features. Prefer only affected VM/WBC or supported stock native tests.
- Never silently set `CWANG=1` or retry using a hosted toolchain after a stock failure. Unset transitional behavior or a link-only artifact is not proof of stock native execution. Report unsupported targets and actual gaps honestly.
- `CWANG=1` is restricted to an explicitly selected user-supplied foreign C ABI, dynamic library or external provider. Current official adapters that still need a separately supplied archive may have explicitly selected `CWANG=1` transitional compatibility receipts only; this is not final/default acceptance. Keep exact pins and do not broaden runtime/platform claims.
<!-- /wang-cwang-policy:v2 -->
