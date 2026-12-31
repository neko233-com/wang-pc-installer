# Wang PC Installer MSI 计划与 CAB

普通与本地化 CAB 计划现支持 32 MiB 载荷，分块计算摘要。测试覆盖 10,559,284 字节合成成员。旧 WMSI0001/2 二进制协议仍限 4 MiB，超出时在分配前返回错误。大包使用独立的 [Cabinet 模块](src/Cabinet.wang)，先用 Size 和 DataStart 确定布局，再以 PayloadOffset 定位逻辑数据，按 32 KiB 边界分块填充，最后用 Seal 原位写头和各块校验和。调用方负责源文件身份、目录布局、数据库组装与回读。

此子包只生成强类型 MSI 表计划和真实未压缩 CAB 字节，**不生成 MSI 数据库**，不写安装目录、注册表，不调用系统安装或重启。默认且唯一验证路径为 `CWANG=0`。`BuildPlan(ProductSpec, List<FileSource>)` 仅处理显式提供的可信文件字节：1–64 个，32MiB 总量限制，仅 x64 当前用户 LocalAppData 单目录及独立开始菜单子目录，ASCII 8.3 文件名，拒绝设备名、路径、大小写重名、无效 GUID 和超限版本。ProductCode、UpgradeCode、PackageCode、Component GUID 必须调用方维护正确跨版本关系，单次计划只校验自身。每个组件独立 HKCU 标记，CAB 名与 File 表序号对应，单文件夹 32KiB 未压缩块及完整 SHA256。没有自定义动作、任意 SQL、PE 验证或签名验证。

`ClassifyNativeOutcome` 只解码已观察到的返回值，0 成功、3010 成功需重启但未发起、1641 成功且重启已发起，不触发任何动作。最终真实 MSI 需要编译器内置 Windows Installer API、固定标准动作/升级序列、签名清单核实、原子发布和 Windows 实机验证，不依赖 WiX 或用户安装的 C 工具链。现阶段不能据此宣称安装/升级/修复/卸载已经通过。请参考 README 的完整边界、官方协议和可复现验证。

公开子包 4323b7a 全新单行 v3 锁 `80647eabc00b2145efddc7d8f03c1a363780b16d3269b9750662a33e6e371633`；禁止 Git 网络后严格检查、VM 无动作返回码解码及 stock0 Linux amd64 静态链接通过，锁不变；安装 child API 19/19 精确与直接扫描一致。Git 可用于依赖获取和源码核实，不是编译工具链。

Windows 真机维护者独立可行性验证：`integration/WindowsComAuthoringProof.ps1` 用系统内置 Windows Installer COM 产生 20480 字节真实 OLE MSI 数据库，精确嵌入 Wang 117 字节 CAB；重新打开只读验证产品/升级/包 GUID、版本、x64 摘要、无 ALLUSERS、3 文件/4 组件/4 HKCU 标记/2 升级行、CAB 字节完全一致。仅合成数据，清理自己临时文件，不安装、写注册表、重启或触及用户产品。这不是 Wang 原生 MSI 生成，也不是完整可执行安装包；动作序列、签名、ICE 和生命周期未验证。

新增纯 `BuildProviderRequest` 固定 WMSI0001 编码（最大 4,210,000 字节），从原产品与文件重新校验构建，拒绝可编辑计划、任意 SQL、路径或动作。精确长度/字段/文件身份/大小/CAB，无尾随；SHA256 仅数据散列，不是验签或授权。文件属性新增必需 Vital 与压缩合计 16896；历史 Windows COM 可行性不推断新属性。VM/WBC 相关各2/2，独立 Python 精确510字节请求和 CAB 散列验证，API21/21。原生提供器和真实 MSI 动作序列仍待验证。

## 本地化长文件名纯计划

`BuildLocalizedPlan` 显式稳定 ASCII 8.3 短名和精确长名，不自动创建别名或改名；额外固定 `NOT SHORTFILENAMES` 约束（实际标准安装动作仍待验证）。拒绝路径、ADS、管道符、前后空格/点、DOS 设备名和交叉大小写冲突。仍为 1–64 文件/32MiB，有界复制后复用原 CAB。语言 1033/1252 保守 ASCII、2052/936 ASCII+U+4E00–U+9FA5 共20,902 汉字，独立 CP936 往返检查通过，不做任意 Unicode 或最佳匹配替换。开始菜单及桌面快捷方式可独立选择，各自 GUID 和 HKCU keypath；仅可移除自己开始菜单子目录，绝不移除桌面目录。

实际纯 VM/WBC/Mac stock0 native 各4/4，旧计划4/4及 WMSI0001 编码1/1 各 VM/WBC。WMSI0001 仍限原 ASCII。编译器 [stock0 原生候选收据](https://github.com/neko233-com/wang-mig/blob/8b3b314023df0a2fff2bd960edaa42ee7736539c/docs/msi-stock-provider.md) 已交叉链接，但 Wine ACL 验证拒绝，无 MSI 字节；物理 Windows NTFS、数据库中文代码页读回和安装生命周期未验证。

物理 Windows 独立维护者收据：`LocalizedCabinet.wang` 从本地化合成计划生成精确 117B CAB；`WindowsComLocalizedProof.ps1` 用系统 Installer COM 导入并重新导出数据库 _ForceCodepage936、语言2052，独立读回中文产品/厂商/文件/两快捷方式和摘要、精确长 EXE/目录、Vital+压缩16896、3 文件/5 组件/5 HKCU 标记/2 快捷方式、长名约束、仅自己的开始菜单目录移除、无 ALLUSERS、CAB117 字节完全一致。真实 OLE MSI 20,480B，SHA256 `3d5327f7367d04b6b0051824f16b2c819d80969b5d99eb34e8e087730b875050`，自有临时文件清理。

另一个物理 NTFS 维护者测试 `WindowsNtfsCustodyProof.ps1` 使用当前令牌、受保护单一可继承 ACE，目录 flags3/protected，子文件 flags16/inherited，mask1F01FF；实际句柄身份/路径/卷/ACL 一致，重新验证后仅用句柄删除并确认不存在。无按路径盲删、全局权限变更或安装。两项是独立 OS 原语佐证，不是 Wang 原生 stock0 MSI 端到端成功；Wine ACL 拒绝仍如实保留，物理 stock PE 读回和生命周期仍待验证。维护者 PowerShell/C# 不属于用户 Wang 编译/运行依赖。

`BuildLocalizedProviderRequest` 新增纯 WMSI0002 版本：24 字节头（magic8、总长u32、文件数/快捷方式flags/语言/代码页u16、保留u32零），固定计数 UTF8 产品/升级/包 GUID、版本、产品/厂商、短长目录、精确长入口；启用的开始菜单/桌面记录固定顺序（GUID/短名/长名），文件顺序短长名/GUID/大小u32，加 CAB 长度u32 和精确 CAB，无尾随，最大4,250,000字节。重新校验构造，不接受可改计划、任意 SQL/路径/动作；失败空字节、散列不是签名。实际 stock0 VM/WBC/Mac native 各2/2，独立 Python 两份金样本精确往返且1297负例拒绝，CN699B/EN553B，同一 CAB117；当前 WMSI1 C 解析器明确拒绝两份 WMSI2，原 WMSI1 正例仍通过。未启用本地化原生写入。

`BuildManagedMsiSequence` 新增纯固定标准安装动作计划，重新校验本地化产品；仅 windows-x64/当前用户/quiet/不重启/拒绝修改覆盖，支持 install/major-upgrade/repair/uninstall 意图，其他拒绝且空结果，始终 CanExecute=false。24 行固定标准动作：FindRelatedProducts25 在 LaunchConditions100 前；Initialize1500 后 RemoveExistingProducts1510（NOT Installed AND WANGOLD）且在 ProcessComponents1600 生成脚本前，Finalize6600 收尾；是回滚设计，不是实际回滚保证。仅自有 INSTALLDIR/开始菜单子目录，不创建/移除桌面或用户根目录。固定 NOT SHORTFILENAMES、NOT ALLUSERS、NOT RollbackDisabled，REBOOT=ReallySuppress；无自定义动作、服务、强制覆盖、重启或应用执行。

实际托管提供器仍需独立验签/精确制品、当前用户及无提升、持有目标 NTFS 身份及长名支持（不能单靠 SHORTFILENAMES）、启用回滚且不改系统策略、精确旧产品状态、无未知/已修改用户文件、明确授权和结果验收再提交保护收据。未知不重放、不用 REINSTALLMODE 强制替换用户修改。纯 stock0 VM/WBC/Mac native 各2/2；独立物理 Windows 维护者参考 `integration/WindowsComStandardSequenceProof.ps1` 通过系统内置 Installer COM 创建并只读重开真实合成 OLE MSI 24,576B，精确14张表、24行有序标准动作（22个真实 NULL 条件）、2个自有 CreateFolder、4个 LaunchConditions、REBOOT=ReallySuppress、无 CustomAction/InstallUISequence、CP936/2052 中文行及摘要、CAB117 精确一致。SHA256 `30a6e153e52e1a93eb156d69b9d2df8855c46d9e089db3c7ee03038ef5ecc440`，自有临时文件已清理。没有安装、写注册表或重启；不证明 Wang 原生数据库生成、ICE、安装/修复/升级/卸载/回滚。PowerShell/COM 为维护者参考工具而非用户构建依赖。

独立 WMSI3 [有界流式分发计划](docs/StreamingDistribution.md)：32MiB/64文件、精准 GUI 字体及 OFL、自定义字体明确选择和许可；与 WMSI1/2 的原生接口分开验收。
