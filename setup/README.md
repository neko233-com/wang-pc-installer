# wang-pc-installer setup (Windows x64)

原生单文件、当前用户（per-user）Windows 安装器引擎，由同一个原生可执行文件承担
打包器（`pack`）与安装器（`install` / `uninstall` / `inspect`）。不依赖 WiX、MSI 数据库、
代码签名证书、管理员权限、Microsoft Store 或任何官方登记。

- 目标平台：Windows x64；仅写 `HKCU` 与 `%LOCALAPPDATA%`、`%APPDATA%`。
- 产物：一个 `.exe`，尾部追加 XPRESS（ntdll format 3）压缩载荷与 56 字节 footer。
- 无签名：SmartScreen 可能提示未知发布者；这是无签名的预期行为，不需要官方登记。
- 双击：安装到 `%LOCALAPPDATA%\Programs\<install_dir>`，写关联/快捷方式/ARP，然后启动应用。
- 命令行：支持静默安装、卸载、版本检查、元数据检查，便于 CI 与烟测。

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

# 静默安装（不弹控制台、不自动启动）；不带 --dir 使用默认目录
App-setup.exe install --silent --no-launch
App-setup.exe install --dir D:\Apps\App --silent --no-launch

# 也可以直接双击 App-setup.exe：安装并启动应用
# 卸载：运行安装目录内生成的 uninstall.exe（或通过 设置 → 应用 / 控制面板 卸载）
"%LOCALAPPDATA%\Programs\App\uninstall.exe" --silent
```

命令退出码：`0` 成功；`1` 运行/数据错误；`2` 参数错误。

参数必须符合明确的命令选项；未知参数、重复参数、缺失值和冲突的启动选项均拒绝。即使文件名为
`uninstall.exe`，`--help`、`-h`、`--version` 也只显示信息，`--dry-run` 返回 2（尚无
dry-run 实现），绝不会隐式进入安装或卸载。无参数仍保留双击安装/卸载行为；仅保留精确的
`uninstall.exe --silent` 供已生成的 ARP 命令使用。非安装文件名下，卸载、安装操作需明确命令。
`--silent` 不可与 `--launch` 同用。

Unknown, duplicate, missing-value or conflicting options fail closed with exit 2. Help/version are
read-only under either basename; unsupported dry-run also exits 2, never invoking installation or
uninstallation. No-argument double-click behavior and exact legacy `uninstall.exe --silent` are retained.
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
file	<目标相对路径用 />	<本机源文件绝对路径>
```

约束：目标路径安全相对；`exe` 必须在根级且出现在 `file` 中；`icon` 非空时必须在 `file` 中。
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

安装时逐个校验解压后文件的长度以及规范小写十六进制文本的 SHA-256，并核对 payload 十六进制文本的 SHA-256；这些不是原始字节 SHA-256，也不是发布者签名。任一校验失败即中止。
stub 保留为安装目录中的 `uninstall.exe`，同时写 `uninstall.wpc` 收据。

## 安装写入内容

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
- 完成后调用 `SHChangeNotify(SHCNE_ASSOCCHANGED)` 刷新资源管理器关联。

## 卸载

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

## 验证

OpenDataTable 的真实安装/卸载/重装/直接打开 `.dt` 烟测位于
`OpenDataTable/tools/setup-smoke.wang`，覆盖哈希、版本、示例文件、`.dt` 关联且无 `.odt`、
「打开方式」、ARP、快捷方式与卸载清理。
