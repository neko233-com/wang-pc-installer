# 签名原始 setup 只读预览

独立可选库，只审验 WPCI v1 的严格未压缩子集，不启用父 setup 的安装/卸载。
`CanonicalRawSetupRecipe` 从正确的 Windows x64 user AOT Manifest 构建精确固定
metadata（根级入口、产品 ID 作各显示/注册表身份，不接受 legacy 清理）。
`VerifyRawSetupStage` 接收来自独立信任渠道的 anchor 摘要/版本、两个 Manifest
摘要、两份 Ed25519 签名及先前收据摘要/版本。一个 Manifest 精确签署
`Container/Setup.exe` 的原始字节摘要，另一个精确签署同产品/版本的目标文件。
只接受独立声明的未安装收据及全部 missing 观察结果，复用 trust StageOnly 计划。
返回成功也不证明真实文件/注册表归属；OwnershipVerified、ExecutionSupported、
ProtectedCommitSupported 始终 false。禁止启动、写入、覆盖、删除、注册、激活。
不验证 PE 可装载性、不等同于 Authenticode/MSI，XPRESS 暂不支持。

容器 ≤16 MiB、读窗口 ≤256 KiB、≤128 文件，持有源文件句柄，严格顺序校验
stub、固定 metadata、文件表、原始内容及 footer；签名容器 SHA-256 和逐文件
原始 SHA-256 都要匹配，legacy 十六进制**文本** SHA 仅作格式一致性校验。
不整包分配，不宣称同 UID 并发修改下快照或未来路径身份；真正执行阶段仍须重新
验证字节、独立归属及事务保护。源大小前后检查并关闭所有摘要/读取句柄。

当前精确本地路径依赖证据：纯 VM/WBC 1/1，各 12 个合成场景的 VM 和 Mac
原生，以及 WBC 集成测试 1/1 都通过；270,858 B 合成容器含跨窗口文件和空文件，
无真实可执行文件/安装/启动。错签名、旧版本、被篡改 stub、错误目标 SHA、
签名但冲突的 metadata/表/压缩声明/legacy SHA 及占用观察全部拒绝。
英文 README 包含精确摘要、编译器与复现命令；非冷装依赖、非 Windows 实机执行。

精确公开源 `c7b7dcd9766fe8191f7b5af459b2c6a0845bfd63` 已完成独立空缓存
三行 v3 冷获取（root、trust、setup/signed 同一提交），Git-only PATH、CWANG=0，
10 模块/309 函数/53 结构体，普通安装依赖消费者 VM 同 12 个只读探针与相同摘要；
锁 SHA256 `2ad4cd210dc5b57818ea1b933aca7373371b1a21a78553dbb4fdbd5c772e0d52`
前后不变。无第二次 native 执行、真实安装或用户数据变更。
