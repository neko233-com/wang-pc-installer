---
name: wang-pc-installer-msi
description: Author bounded per-user Windows MSI table plans and deterministic uncompressed CAB bytes without writing or installing an MSI.
---
# Wang MSI authoring

- `BuildPlan(ProductSpec,List<FileSource>)` returns checked typed rows and real CAB bytes. Input trusted explicit bytes, one x64 current-user folder, 1–64 files, total32MiB, ASCII8.3 basename, exact EXE entry name. Distinct valid uppercase GUIDs; caller maintains cross-version Product/Upgrade/Package/component identity. Failure returns empty rows/CAB, no partial. `DatabaseSupported` deliberately false.
- MSI HKCU registry key paths, fixed File/Cab order, embedded stream descriptor, shortcut and own directory removal, older/downgrade detection, no installer actions or arbitrary SQL. Plans are data not immutable execution authority; verify root signature and reconstruct internal rows before a future writer. Never present a CAB or plan as an MSI.
- `ClassifyNativeOutcome` only maps observed raw 0/3010/1641; never calls reboot or installer. Windows native provider must use typed compiler-shipped Windows Installer APIs, no external WiX/SDK/compiler. No production IDs or user install tests.
- `CWANG=0 bash RunProof.sh` focused strict VM/WBC and independent Python/libarchive CAB parser/extractor. Test tools are not runtime dependencies. Optional empty-PATH static Linux target build; Windows actual not verified. Read README, official references and exact pinned app v3 child snapshot.

Native actual: stock0 Linux amd64 target static ELF `da1aa6b085e397c791cbff57937fde69892fc71d8b61b932067f50d5516f105c`, built with empty PATH; cached amd64 guest on AArch64 Kiri (`blackengine-kiri-linux:local` exact image `sha256:13ed716f97b73e4fa73d23edd80b16226b37913827dbc021401ae4b2d2d8f4a1`), network-none, UID65534, cap-drop ALL, 128MiB/1 CPU. Guest output byte-identical to VM, both CABs pass independent parser and libarchive extraction; owned container removed. Guest ABI only, no physical x64 throughput or real Windows MSI claim.

- Exact installed source4323b7a one-row v3 lock80647eab unchanged offline, strict3/69/22, VM no dispatch and stock0 Linux static link only; API19/19 direct and installed entries match. Git source custody allowed, external C toolchain not.
- Maintainer-only actual Windows COM authoring script `integration/WindowsComAuthoringProof.ps1` generated synthetic 20KiB real MSI compound database and verified exact CAB stream/summary/rows read-only; no installation. No Feature/Shortcut/action sequence or ICE, not a Wang-native MSI generator. PowerShell is a test tool, not user build dependency.

- `BuildProviderRequest` revalidates trusted product/files, emits fixed WMSI0001 counted ASCII identity/file fields plus exact CAB, max4,210,000 bytes; no arbitrary SQL/path/action or mutable plan authority. Exact510-byte synthetic request verified independently, stock0 VM/WBC affected2/2. File rows mandatory Vital+compressed16896; historical COM only prior schema. Native reader must revalidate before any OS operation, compiler candidate cross-links; Wine ACL red, no MSI bytes, physical Windows pending.

- BuildLocalizedPlan: explicit stable short and exact long names, 1033/1252 ASCII or 2052/936 conservative Han, independently optional menu/desktop GUID+HKCU keypaths, no Desktop directory removal, fixed NOT SHORTFILENAMES. Pure data only, no localized native envelope or install claim.
- Maintainer-only physical Windows localized COM reference: actual codepage936/2052, Chinese long names+summary, 12 fixed tables, 3 files/5 HKCU components/2 shortcuts, exact CAB117, own cleanup. Separate physical NTFS protected owner ACE/inherited child and handle-only cleanup PASS. Neither proves Wang stock provider end-to-end; keep Wine ACL red and physical stock PE actual open. Never run installer on synthetic bytes.
- BuildLocalizedProviderRequest: separate WMSI0002 typed version, fixed24B header, explicit UTF8 locale/alias/shortcut flags and records, file identity/size and exact CAB, cap4,250,000, no trailing or partial; independent parser two golden +1297 refusals, VM/WBC/Mac native2/2 each. Native WMSI1 parser rejects2. Never pass to current native authoring, no authentication from SHA alone.
- BuildManagedMsiSequence: pure fixed24 standard action order, early FindRelatedProducts, RemoveExistingProducts1510 between Initialize1500 and script-generating ProcessComponents1600; rollback actual not proven. Per-user x64 quiet no restart or forced modified-file overwrite, own folders only, preflight IDs not proof, CanExecute false. No custom/service actions or actual lifecycle.

- Maintainer-only physical standard sequence COM reference `integration/WindowsComStandardSequenceProof.ps1`: real 24,576B database, exact 14 tables/24 ordered rows/22 SQL NULL conditions/two owned folders, four launch conditions, REBOOT=ReallySuppress, no CustomAction/InstallUISequence, CP936/2052 and CAB117 exact. No install or stock Wang native authoring/ICE/lifecycle acceptance; own scratch cleaned.

## Canonical Wang source naming

Consumer dependency/import aliases use PascalCase (recommended `Msi`). Preserve exact distribution package names, Git origins, selectors, child subdirectories and lock pins; same-repository dependencies use `Installer`, `Trust` and `Dmg` where declared. No lowercase legacy aliases or implicit case folding. Keep all types top-level.

- Current BuildPlan and BuildLocalizedPlan accept 32 MiB aggregate. The
  wire ABI stays at 4 MiB. For larger distributions use src/Cabinet.wang,
  check Size before allocating, copy verified windows across 32 KiB block
  boundaries and Seal inside a new private extent. Test the two boundaries
  independently. Treat generated containers separately from OS acceptance.
