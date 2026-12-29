# Wang PC Installer MSI 计划与 CAB

此子包只生成强类型 MSI 表计划和真实未压缩 CAB 字节，**不生成 MSI 数据库**，不写安装目录、注册表，不调用系统安装或重启。默认且唯一验证路径为 `CWANG=0`。`BuildPlan(ProductSpec, List<FileSource>)` 仅处理显式提供的可信文件字节：1–64 个，4MiB 总量限制，仅 x64 当前用户 LocalAppData 单目录及独立开始菜单子目录，ASCII 8.3 文件名，拒绝设备名、路径、大小写重名、无效 GUID 和超限版本。ProductCode、UpgradeCode、PackageCode、Component GUID 必须调用方维护正确跨版本关系，单次计划只校验自身。每个组件独立 HKCU 标记，CAB 名与 File 表序号对应，单文件夹 32KiB 未压缩块及完整 SHA256。没有自定义动作、任意 SQL、PE 验证或签名验证。

`ClassifyNativeOutcome` 只解码已观察到的返回值，0 成功、3010 成功需重启但未发起、1641 成功且重启已发起，不触发任何动作。最终真实 MSI 需要编译器内置 Windows Installer API、固定标准动作/升级序列、签名清单核实、原子发布和 Windows 实机验证，不依赖 WiX 或用户安装的 C 工具链。现阶段不能据此宣称安装/升级/修复/卸载已经通过。请参考 README 的完整边界、官方协议和可复现验证。
