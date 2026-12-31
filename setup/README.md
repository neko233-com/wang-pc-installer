# wang-pc-installer stock WPCI v1

The current entry builds a Windows x64 **inspection-only** raw container with
Wang 1.1.0 at 96c6d9b5, explicit CWANG=0. The packer runs on the build host.
Supply a verified Windows x64 PE stub and an independently prepared canonical
user AOT manifest. It does not discover the process path or load a system DLL.
The older Win.wang helper is outside the active import graph.

## Build and check

Run in setup/ with the reviewed compiler on PATH. Use separate owned output
directories. Acquire the exact root dependency once. Preserve the v3 lock.

```sh
export CWANG=0
wang get . --reachable --install Installer --commit 2a8a66465a1f706ecc8fd654d2326489ab5f979c
wang check .
wang test tests --strict -j 1
wang test tests --strict --native -j 1
wang build-bin . --target windows --mode server --no-plugins -o build/windows
wang build-bin . --mode server --no-plugins -o build/host
```

On Windows use the Windows build as the host. For a cross-build, execute only
the native host. Run from the consumer's working directory with all input
and output paths in that sandbox. Output is new-only. On macOS use a relative
path in a fresh owner-private 0700 directory on local storage. Supply paths and
digests from the reviewed build. Options are positional and exact.

```sh
"$HOST" pack --stub "$STUB" --stub-sha256 "$STUB_SHA" --recipe "$RECIPE" --manifest "$MANIFEST" --output "$OUT"
"$HOST" inspect --input "$OUT" --manifest "$MANIFEST" --stub-sha256 "$STUB_SHA"
```

`inspect --input FILE` checks structure and internal checksums only. Use the
independently built inspector with both comparisons for release evidence.
Do not execute an untrusted container to verify itself. Keep the source
recipe local. Only target names enter metadata. No signing key is needed to
inspect. Hash checks do not authenticate a publisher.

The packer requires the same product, version, entry, ordered paths, sizes
and raw SHA-256 as the canonical Windows user manifest. The parser still
understands supported_types and post-install fields, but stock pack refuses
nonempty hooks and legacy migration hints. New metadata is canonical
`wang-pc-setup-recipe/1`. Table order is ASCII case-folded. Only raw
compression code 0 is accepted by this entry. Historical XPRESS containers
are outside its scope. The older signed subprofile has a separate exact
metadata contract and cannot authorize this unsigned profile.

## Boundaries

- WPCIPAY1 header and table, uncompressed payloads, 56-byte WPCISET1 footer.
  The older per-file and payload SHA fields hash lowercase hex text. The
  manifest, stub and container digests hash actual bytes. Do not interchange
  them. The reader requires exact extent, supported machine headers, canonical
  metadata, path correspondence, byte counts, digests and end of data.
- 1–128 nonempty files, at most 16 MiB for the entire image. Input and hash
  chunks up to 256 KiB. Assembly and readback each use a bounded full-image
  buffer. Larger distributions need a different profile.
- New-only atomic publication up to 8 MiB. Larger Apple ARM64 output uses
  the cooperating private writer. Larger Windows output reserves a fresh
  peer stage in an independently owned cooperative build directory, checks
  its bytes, and requests same-parent no-replace rename. A failure can leave
  the stage. Inspect before retrying. This is a build operation with no
  installation rights. The Windows branch is cross-linked only.
- `help` and `version` are read-only. Invalid syntax returns 2. Invalid data
  returns 1. Double-click and recognized install/uninstall requests refuse
  with OwnershipAuthorityUnavailable. No registration, launch, overwrite
  of installed files, uninstallation, elevated privilege, or rollback.
  The new program never trusts a receipt for these actions.

## 中文

当前入口使用纯 Wang 打包和回读未压缩的 Windows x64 WPCI 文件。命令见上文。
显式指定已校验的引导程序和摘要，按规范清单顺序读取配方中的文件，源路径不进入产物。
校验文件、清单、容器及引导程序。整包不超过 16 MiB，最多 128 个非空文件。
Apple ARM64 大包要求 0700 自有目录。Windows 大包使用同目录独占临时文件，
验证后仅新建发布。此分支只做了交叉链接。未签名检查包不具备安装权限。
禁止启用旧版 FFI 入口、覆盖、注册表写入、安装后钩子或从旧收据推导归属。
