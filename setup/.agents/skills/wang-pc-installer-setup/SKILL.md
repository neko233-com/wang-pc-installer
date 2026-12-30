---
name: wang-pc-installer-setup
description: Experimental Windows x64 unsigned WPCI v1 pack/inspect format; installation and uninstallation explicitly unavailable.
---
Use explicit `pack --recipe FILE --output SETUP.exe` for an authorized output and `inspect`/help/version for read-only metadata. Unknown/dry-run/duplicate/conflicting flags fail closed. All install and uninstall forms, including double-click, legacy ARP and temp cleanup, refuse with OwnershipAuthorityUnavailable; no writes, deletion, registry activity or launch. v1 receipts are syntactic metadata only, not proof of file/registry ownership or trusted identity. Canonical payload table count/order/paths checked; legacy SHA covers lowercase hex text, not raw bytes. Historical lifecycle code remains dormant, never re-enable it from an unsigned receipt. Optional signed raw verifier `signed/` is separately read-only with independent anchor, dual publisher signatures and raw digests. Read `README.md`. Explicit CWANG=0 default, no external compiler fallback; only affected pure tests. Do not run actual user installer or uninstall, and do not claim current physical Windows stock0 execution from historical receipts.

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `Setup`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.
