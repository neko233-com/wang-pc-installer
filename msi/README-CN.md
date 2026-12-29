# Wang PC Installer MSI 计划与 CAB

此子包只生成强类型 MSI 表计划和真实未压缩 CAB 字节，**不生成 MSI 数据库**，不写安装目录、注册表，不调用系统安装或重启。默认且唯一验证路径为 `CWANG=0`。`BuildPlan(ProductSpec, List<FileSource>)` 仅处理显式提供的可信文件字节：1–64 个，4MiB 总量限制，仅 x64 当前用户 LocalAppData 单目录及独立开始菜单子目录，ASCII 8.3 文件名，拒绝设备名、路径、大小写重名、无效 GUID 和超限版本。ProductCode、UpgradeCode、PackageCode、Component GUID 必须调用方维护正确跨版本关系，单次计划只校验自身。每个组件独立 HKCU 标记，CAB 名与 File 表序号对应，单文件夹 32KiB 未压缩块及完整 SHA256。没有自定义动作、任意 SQL、PE 验证或签名验证。

`ClassifyNativeOutcome` 只解码已观察到的返回值，0 成功、3010 成功需重启但未发起、1641 成功且重启已发起，不触发任何动作。最终真实 MSI 需要编译器内置 Windows Installer API、固定标准动作/升级序列、签名清单核实、原子发布和 Windows 实机验证，不依赖 WiX 或用户安装的 C 工具链。现阶段不能据此宣称安装/升级/修复/卸载已经通过。请参考 README 的完整边界、官方协议和可复现验证。

公开子包 4323b7a 全新单行 v3 锁 `80647eabc00b2145efddc7d8f03c1a363780b16d3269b9750662a33e6e371633`；禁止 Git 网络后严格检查、VM 无动作返回码解码及 stock0 Linux amd64 静态链接通过，锁不变；安装 child API 19/19 精确与直接扫描一致。Git 可用于依赖获取和源码核实，不是编译工具链。

Windows 真机维护者独立可行性验证：`integration/WindowsComAuthoringProof.ps1` 用系统内置 Windows Installer COM 产生 20480 字节真实 OLE MSI 数据库，精确嵌入 Wang 117 字节 CAB；重新打开只读验证产品/升级/包 GUID、版本、x64 摘要、无 ALLUSERS、3 文件/4 组件/4 HKCU 标记/2 升级行、CAB 字节完全一致。仅合成数据，清理自己临时文件，不安装、写注册表、重启或触及用户产品。这不是 Wang 原生 MSI 生成，也不是完整可执行安装包；动作序列、签名、ICE 和生命周期未验证。

新增纯 `BuildProviderRequest` 固定 WMSI0001 编码（最大 4,210,000 字节），从原产品与文件重新校验构建，拒绝可编辑计划、任意 SQL、路径或动作。精确长度/字段/文件身份/大小/CAB，无尾随；SHA256 仅数据散列，不是验签或授权。文件属性新增必需 Vital 与压缩合计 16896；历史 Windows COM 可行性不推断新属性。VM/WBC 相关各2/2，独立 Python 精确510字节请求和 CAB 散列验证，API21/21。原生提供器和真实 MSI 动作序列仍待验证。
