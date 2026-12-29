# wang-pc-installer

Wang 原生 PC 安装器工具，目标 Windows x64 MSI 与 macOS arm64/x64 DMG，
不支持 Linux 安装器。首阶段仅为**清单、哈希、严格 dry-run 计划**，不生成 MSI/DMG、
不安装、写注册表、提升权限、删文件、自动更新或修补运行中的 AOT。

- 默认用户级，系统级必须显式指定，仍不是实际权限。稳定产品ID、版本、目标、
  AOT/WBC入口、文件大小和SHA256；512文件、逻辑总大小1TiB，不分配巨大数据。
  路径可移植ASCII、拒绝穿越/绝对路径/ADS/Windows保留名/大小写碰撞/文件父级冲突。
- `ParseCanonicalManifest` 严格复序列化检查；`MatchSmallPayload` 仅验证1MiB内
  实际字节及哈希，不声称文件流验证。
- `PrepareEd25519Transcript` 固定领域、算法、可信公钥原始32字节、key ID、公钥签名64字节；
  仅形状成功，不是密码学验签，状态固定 unsupported_verifier；不可根据调用方布尔值信任，
  不执行 apply。未来使用官方内置可信验证器、单独提供信任根/撤销和防降级策略。
- `PlanInstaller` 仅基于调用方观察的旧安装回执版本及精确文件状态，规划安装/修复/
  更新/卸载；旧文件哈希确认后才提出替换或删除，绝不接管未知文件，即使哈希相同；
  任何冲突阻断整个计划。幂等、不自动重试、不扫描或删除无关用户资料。
- `RollbackAction` 是未来执行器必须满足的条件，需持有旧代和明确无覆盖发布、持久化日志；
  现在未执行回滚。JSON 精确整数用十进制字符串，机器可读但不是授权或可信文件回执。
  AOT既有变更需停止/重启，卸载只需停止；WBC ABI/schema一致仅元数据兼容，不等于激活。
- Windows 真 MSI/CAB 与标准用户安装修复升级卸载，macOS 真 UDIF DMG 与托管 .app 生命周期，
  签名/公证和回滚是不同的验收项。无 WiX、无 Linux 安装器、无用户实际迁移。

显式 CWANG=0 纯 VM/WBC 各6/6，独立JSON验证VM与Linux amd64目标实际通过（Kiri ARM64主机，
不是实际安装器或物理性能）；无用户外部工具链。完整复现及哈希见英文。
[English](README.md) | [中文 API](docs/api/zh-CN/index.html) | [计划](PLAN.md)
