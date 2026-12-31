# wang-pc-installer

当前 [WPCI 入口](setup/README.md) 使用纯 Wang 原始载荷封装和独立回读，历史 XPRESS 记录仅适用于旧版。没有开放真实安装。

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

## 只读 Agent CLI

`src/Main.wang` 独立入口，原库入口不变。命令 manifest、signature、install、repair、update、
uninstall；后四者必须显式--dry-run，默认结构化JSON，exit0仅检查/计划通过，2参数错误，
3形状/读取/冲突/过期，4实际执行或验签不可用。系统范围 --allow-system 仅规划许可，非提权。
输入通过有界持有句柄读、拒绝跟随链接、前后尺寸和严格UTF8检查，不写文件，不扫描真实安装目录。
支持规范调用方回执/观察正文，格式见英文；不是可信持久回执。
可选同目录二进制 CMD/PS1/sh 包装器，不强制Shell。实际VM CLI19/19；Linux amd64目标原生
20/20（仅开发验证，Kiri ARM64主机），普通UID65534无能力、8MiB noexec输入目录、只读挂载
含空格的同目录sh包装器；全部输入哈希不变。首轮复制包装器到noexec失败，改只读挂载后通过。
Win64 PE仅链接，CMD/PS1未实际执行；macOS arm64完整CLI stock链接固定槽容量不足，未回退。
MSI子库见 [msi](msi/README.md)，真实安装生命周期尚未签收。
Windows 独立实验性单文件 EXE 格式见 [setup](setup/README.md)：当前仅支持 `pack` / `inspect`，安装/卸载明确拒绝（`OwnershipAuthorityUnavailable`）。旧版曾报告实机烟测，但 unsigned v1 收据无法证明文件、目录和注册表归属；在独立可信归属与事务执行能力就绪前，不开放安装、覆盖、卸载或启动。
目录前缀大小写一致性：清单或新旧并集内 Data/A 与 data/B 现在明确拒绝，不静默合并。当前受影响纯VM/WBC各8/8、CLI VM19/19；此前原生20/20为历史精确阶段。
可扩容Apple stock编译器已解决此前本CLI固定槽容量缺口：精确root e56a8b5实际Mac arm64只读CLI20/20（含空格sh包装路径），无安装。DMG子库 [dmg](dmg/README.md) 纯Wang原始APM UDIF容器经真实OS校验并只读挂载自有测试.app后卸载；历史原始HFS由可选维护者OS工具测试输入。新增纯Wang有界HFSX v5/APM构造，固定2MiB卷、最多32条/1MiB数据，实际stock0 Mac原生、独立只读fsck和挂载四个文件（含空文件）及权限一致后卸载，无执行或安装。托管安装与更广泛文件系统仍待验收。
独立 [trust](trust/README.md) 子包已实现独立提供信任策略和真实Ed25519验签，stock0 VM/WBC/Linux amd64及实际Mac arm64冷消费正反验证；根CLI仍仅形状，Mac x64/Win安装器信任验收独立。无需签名私钥在运行时，不实际安装。

独立 [signed DMG](dmg/signed/README.md) 子包绑定真实独立发布者签名、精确载荷及Mac arm64应用ID/版本/入口/架构，实际stock0原生构造真实合成AOT应用DMG并只读校验，不执行、不OS签名或安装。

trust签名策略日志：独立提供/保护期望锚，真实签名版本/最低版本/轮换撤销，拒绝相对于期望锚重放/分叉/截断；Mac实际私有仅新建缓存碰撞/readback。ProtectedCommitSupported=false，无保护持久CAS或托管安装。

trust新增签名不可变代次dry-run，真实候选签名和独立期望锚/回执，完整仅新建暂存/复验/保护CAS意图、显式卸载，保护下限等于发行版才允许变更激活，不隐式回滚。未实现组合激活权威/可恢复无活动状态、保护提交或实际安装。

trust新增签名StageOnly下限提升前暂存意图、真实签名前/目标权威组合CAS意图及保护无活动候选，纯恢复分类前/暂存/分裂/无活动/目标/未知，低下限不启动、不重放、必须物理复验，实际Mac原生纯测，无保护权威实现或实际写入。

独立明确授权的精确签名合成开发fixture：复验公开签名及只读挂载，精确复制声明文件到自有临时目录、卸载后直接运行无害marker一次，exit0/精确输出/清理，无LaunchServices、登记、OS签名或托管安装。

独立 [Agent preview CLI](trust/cli/README.md) 子包实际签名暂存/代次/意图/恢复只读JSON，严格参数/独立期望摘要版本/强制dry-run、权威/物理/动作/启动全false，Mac stock0原生外部38/38输入不变及可选同目录sh/PS1/CMD（Mac sh实际2/2），根CLI仍形状，无保护CAS或托管安装。

[有界GUI分发配方](dmg/README-CN.md) 支持固定16MiB HFSX、声明载荷<=15MiB及256KiB窗口；[签名流子包](dmg/signed/README-CN.md) 已实际完整验证各载荷/原始/镜像SHA并发布一个Mac普通协作new-only 16,814,167字节镜像，含固定字体/OFL与合成AOT应用，独立CRC/只读挂载/文件模式/卸载通过。无托管安装、应用运行、OS签名、持久化或保护提交。

## 规范依赖名

消费者使用 PascalCase 依赖键及同名 import：根模块 `Installer`、`Trust`、`Dmg`、`SignedDmg`、`Msi`、`Setup`、`SignedSetup`、`InstallerPreview`（对应子模块）。发行包名、Git 来源及子模块定位保持不变；锁定精确版本，明确使用 `CWANG=0`，不提供旧小写导入兼容。
