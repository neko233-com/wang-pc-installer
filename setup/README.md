# wang-pc-installer setup (Windows x64)

实验性 Windows x64 单文件 XPRESS 容器。当前只开放显式 `pack`、`inspect` 和只读帮助/版本。
**安装与卸载暂时不可用**：所有命令形式（含双击、静默、临时清理和历史 ARP）返回 1，
`OwnershipAuthorityUnavailable`，不写文件、不删除、不改注册表、不启动应用。
旧实现保留但不接入入口；unsigned v1 收据没有独立可信文件、目录、注册表归属及事务保护，
不能授权覆盖或删除已经安装/修改过的文件。没有绕过开关。移交到签名及事务体系前，不要用于真实安装。

Experimental unsigned single-file format, pack/inspect only. All install/uninstall routes
return 1, including double-click and legacy ARP. No mutation or launch is dispatched.
The old implementation is retained dormant; a valid-looking v1 receipt is not ownership authority.
This is not an MSI replacement or a verified lifecycle at this revision.

独立的双签名原始容器只读审验与 StageOnly 计划见 [signed](signed/README-CN.md) / [English](signed/README.md)，仍不提供安装或激活。

## 构建

需要 Wang 1.0.10：

```powershell
$wang = Join-Path $env:LOCALAPPDATA 'wang/versions/v1.0.10/wang.exe'
& $wang build-bin src\Main.wang --backend native --no-plugins -o build
```

生成 `build\wang-pc-installer-setup.exe`（约 260 KB，作为 stub 与安装器）。

## 用法

```powershell
# 打包：以自身为 stub，追加 payload 与 footer
wang-pc-installer-setup.exe pack --recipe app.recipe --output App-setup.exe

# 检查产物元数据、文件数、payload 字节数与 SHA-256
App-setup.exe inspect

# 以下命令暂时明确拒绝（exit 1），无实际安装、卸载或启动
App-setup.exe install --silent --no-launch
uninstall.exe --silent
```

命令退出码：`0` 成功；`1` 运行/数据错误；`2` 参数错误。

参数必须符合明确的命令选项；未知参数、重复参数、缺失值和冲突的启动选项均拒绝。即使文件名为
`uninstall.exe`，`--help`、`-h`、`--version` 也只显示信息，`--dry-run` 返回 2（尚无
dry-run 实现），绝不会隐式进入安装或卸载。无参数和精确的历史 `uninstall.exe --silent` 仍识别为操作请求，但当前均被归属门拒绝。
`--silent` 不可与 `--launch` 同用。

Unknown, duplicate, missing-value or conflicting options fail closed with exit 2. Help/version are
read-only under either basename; unsupported dry-run also exits 2, never invoking installation or
uninstallation. No-argument and exact legacy ARP forms are recognized but refused before mutation.
Pure routing tests (2/2 VM and 2/2 WBC, explicit CWANG=0) and a source-only package check cover this
change; no setup executable or mutating action was run. This is an unsigned experimental setup
engine, not the signed MSI/DMG pipeline: receipt/path/registry ownership and rollback protection are
not established by this gate. Do not use untrusted setup payloads or receipts.

## recipe 格式（UTF-8，tab 分隔）

```text
wang-pc-setup-recipe/1
product	<稳定产品id>
name	<显示名>
version	<版本>
publisher	<发布者>
description	<说明>
exe	<根级 exe 相对路径>
icon	<图标相对路径，可与 exe 相同>
install_dir	<%LOCALAPPDATA%\Programs 下的目录名>
shortcut	<开始菜单快捷方式名>
reg_root	<HKCU 注册表根>
capability_name	<RegisteredApplications 值名>
prog_id	<文件关联 ProgId>
ext	<关联扩展名，如 .dt>
assoc_desc	<文件类型描述>
legacy_prog_id	<旧 ProgId，安装/卸载时清理，可空>
legacy_ext	<旧扩展名，可空>
legacy_uninstall_key	<旧 HKCU 卸载键，可空>
supported_types	<额外 Open With 支持的后缀，逗号分隔，可空>
post_install	<安装后传给主程序的字面 CLI 参数，可空，如 git-integrate>
post_uninstall	<卸载前传给主程序的字面 CLI 参数，可空，如 git-integrate --remove>
file	<目标相对路径用 />	<本机源文件绝对路径>
```

`post_install`/`post_uninstall` 只允许受限的可打印字符（拒绝引号、`;`、`&`、`|`、重定向等 shell 语法），由安装器直接作为参数传给产品 exe，不经过 shell；在设置/卸载运行时触发（当前受上方安全门拦截，尚不会执行）。

约束：目标路径只接受规范 `/` 相对表示，拒绝设备名、保留卸载名、短名波浪号、控制字符、尾随点/空格、重复与大小写目录前缀冲突；`exe` 必须在根级且出现在 `file` 中；`icon` 非空时必须在 `file` 中。
`version`、`name`、`exe`、`install_dir` 必填。

## payload 格式

小端序：

```text
"WPCIPAY1" (8 bytes)
version u32 = 1
metaLen u32
meta UTF-8（即上面的 recipe 文本，含 file 目标行）
fileCount u32
repeat fileCount:
  nameLen u32
  target UTF-8
  rawSize u64
  storedSize u64
  compression u32 (0 raw, 3 XPRESS)
  sha256 (32 bytes)
file data...（按表顺序连续存放）
```

footer 56 字节，位于整个 `.exe` 末尾：

```text
"WPCISET1" (8 bytes)
payloadOffset u64
payloadSize u64
payloadSha256 (32 bytes)
```

旧版安装实现逐个校验解压后文件的长度以及规范小写十六进制文本的 SHA-256，并核对 payload 十六进制文本的 SHA-256；这些不是原始字节 SHA-256，也不是发布者签名。任一校验失败即中止。
stub 保留为安装目录中的 `uninstall.exe`，同时写 `uninstall.wpc` 收据。

## 历史安装（当前不可执行）写入内容

- 文件：`<installDir>` 下所有 recipe 文件、`uninstall.exe`、`uninstall.wpc`。
- 快捷方式：`%APPDATA%\Microsoft\Windows\Start Menu\Programs\<shortcut>.lnk`。
- 文件关联（`HKCU\Software\Classes`）：`<ext>` 默认 ProgId、`Content Type`、`PerceivedType`、
  `OpenWithProgids`；`<progId>` 默认描述、`FriendlyTypeName`、`DefaultIcon`、`shell\open\command`。
- 打开方式：`Applications\<exe>` 的 `FriendlyAppName`/`ApplicationName`/`DefaultIcon`/
  `shell\open\command`/`SupportedTypes\<ext>`。
- 启动定位：`App Paths\<exe>` 默认路径与 `Path`。
- 默认应用登记：`RegisteredApplications\<capability>` 指向 `<reg_root>\Capabilities`，
  其下 `ApplicationName`/`ApplicationDescription`/`ApplicationIcon`/`FileAssociations\<ext>`。
- 添加或删除程序（当前用户）：`Software\Microsoft\Windows\CurrentVersion\Uninstall\<capability>`，
  含 `DisplayName`/`DisplayVersion`/`Publisher`/`DisplayIcon`/`InstallLocation`/
  `UninstallString`/`QuietUninstallString`/`NoModify`/`NoRepair`/`EstimatedSize`。
- 旧关联清理：删除 `legacy_prog_id` 树、`legacy_ext\OpenWithProgids\legacy_prog_id`
  与 `legacy_uninstall_key`。
- 特殊处理：`supported_types` 登记到 `Applications\<exe>\SupportedTypes`；`post_install` /
  `post_uninstall` 在主程序 exe 上触发（例如 `git-integrate` 注册 Git 合并驱动与 mergetool，
  卸载时 `git-integrate --remove`）。
- 完成后调用 `SHChangeNotify(SHCNE_ASSOCCHANGED)` 刷新资源管理器关联。

## 历史卸载（当前不可执行）

- 运行 `<installDir>\uninstall.exe`：复制自身到 `%TEMP%\wpc-uninstall-<pid>.exe` 后交接，
  由临时副本删除安装目录内全部文件和收据、移除空目录、开始菜单快捷方式、全部 HKCU 注册项，
  最后 `MoveFileExW(..., MOVEFILE_DELAY_UNTIL_REBOOT)` 延迟删除临时副本自己。
- 重复安装同版本直接覆盖文件并重写注册表；升级时通过 `legacy_*` 清理历史关联。

## 格式单元测试

```powershell
$wang = Join-Path $env:LOCALAPPDATA 'wang/versions/v1.0.10/wang.exe'
& $wang test setup\tests -j 1 --strict
& $wang test setup\tests --native -j 2 --strict
```

覆盖十六进制小端编码、recipe 默认值与旧关联字段、非法/穿越路径拒绝、含中文目标的
payload 打包/解析往返与 SHA-256、footer 往返及篡改检测（4/4 VM + 4/4 native）。

## 历史验证（当前执行不可用）

原作者报告 OpenDataTable 的真实安装/卸载/重装/直接打开 `.dt` 烟测位于
`OpenDataTable/tools/setup-smoke.wang`，覆盖哈希、版本、示例文件、`.dt` 关联且无 `.odt`、
「打开方式」、ARP、快捷方式与卸载清理。

## 当前安全门 / Current gate

- 规范 v1 收据候选必须与完整规范 metadata 精确相符；拒绝重复字段、额外源路径、任意/保留注册表根与 legacy 清理权限。候选只做纯语法检验，不能证明实际 Win32 别名、重解析点、目录身份、ACL 或注册表/文件归属，也不会授权删除修改过的文件。
- Payload 表文件数量及顺序必须与 recipe 精确匹配。拒绝重复/冲突路径、危险路径与表不一致。
- Pure custody tests exercise valid-looking unsigned receipts, malformed registry/path/table declarations and refusal under both executable basenames. No setup executable, installation, uninstallation, file deletion, reboot or registry action was run.
