# wang-pc-installer-trust

独立显式发布者信任策略与真实Ed25519清单验签子包。根CLI保持仅形状检查，不因当前
历史编译器缺少Mac/Win原生Ed提供者而无法编译。信任策略必须独立提供，不能从待验证清单获取任意信任根。

- BuildPublisherTrustPolicy：精确产品/目标/范围/产物类型、最低数值版本、正策略版本、
  原始32字节公钥及SHA256 key ID、最多64个排序唯一撤销ID；规范正文<=8192字节，精确哈希。
  解析严格复建，检测列表变更。策略版本与版本下限由调用方独立授权提供，不是持久防回滚库。
- VerifyManifestSignature：复验清单策略、当前策略版本、受众、最低版本、指定活动key ID、
  撤销，调用官方 Crypto.VerifyEd25519 真实验证领域正文和64字节签名；只有真实成功才Verified=true。
  错误实际签名者/修改清单/签名、错误受众、过旧版本、撤销、过期策略等拒绝，
  所有结果 ExecutionSupported=false，不执行安装、写信任库、签名、激活热更新或改运行程序。
- 当前显式 CWANG=0 VM/WBC各2/2，通过独立合成签名；维护者可选OpenSSL临时生成合成密钥，
  私钥已删，只提交公钥签名及哈希。Linux amd64目标原生实际正反验证通过，普通UID65534无能力，
  Kiri ARM64主机，子进程空PATH。历史编译器Native Mac/Win Ed提供者未支持；无外部工具回退。
  Linux仅开发验证非安装器产品。未来独立保护信任库、防回滚历史、持有完整文件事务，
  OS签名和公证分别验收。详见英文精确哈希及范围。

### 冷安装消费验证

固定公开源码 `922d638647533e0baa2ac96aa297a2954d64e647`，新建普通消费工程，
具名获取 trust 子包及同仓同提交根包，v3 lock 两条记录不变。显式 stock
CWANG=0、干净 HOME 和仅 Git 的包校验 PATH，strict 5 模块/134 函数/28 结构，
实际冷消费 VM 验证合成真实签名及相同拒绝用例。lock SHA-256
`c5f21498b29189edc1eabe40b3c7ec8562887feb0ed14c5ef94be3b0a9c110dd`。
冷消费 Linux x64 ELF 仅链接，哈希见英文，与之前直接源码原生实际运行产物不同，
不宣称原生冷运行。精确锁定子包 API 六项均有双语说明且与直接源码一致，
确定性 Check 通过。未实际安装或写入信任库。

Mac arm64后续：原精确冷根+trust源码922d638、lock c5f21498不变，公开核心495e8e7f
自带真实Ed提供者，显式stock0严格5/134/28，干净HOME及仅Git包校验PATH构造原生，
运行时空PATH验证相同独立签名与所有反例，ExecutionSupported=false。精确compiler/Mach-O
见英文。此合成清单受众是Windows x64而执行宿主Mac arm64，不代表Windows执行或Mac安装。
Mac x64/Windows安装器信任验收独立，无签名/写信任库/实际安装。

## 签名信任日志及独立保护锚边界

BuildTrustGenesis / ParseTrustAnchor 仅构造规范完整性检查点，初始策略与当前期望锚必须
由调用者独立授权/保护，候选清单、本地日志或自造锚不提供信任。PrepareTrustTransition
严格相同受众、版本+1、最低版本不降低、撤销超集，轮换必须撤销旧key、新key活动且独立
签署接受正文（绑定旧授权正文摘要及新key ID）。非轮换禁止额外接受签名。
BuildTrustRecord / AdvanceTrustJournal 真实Ed验证旧授权及新key接受、精确前锚，
输出规范记录、哈希、单一版本缓存文件名、CAS预期旧锚摘要及候选新锚。
ProtectedCommitSupported始终false，不持久写保护锚。VerifyTrustJournal 在<=64条/
512KiB、每条<=9000字节内复验链且完全匹配独立保护期望锚，拒绝重放、有效签名分叉、
截断/错序、回滚。VerifiedRelativeToProtectedAnchor仅证明匹配调用者提供的独立锚，
不证明其存储已保护；特权攻击同时回滚日志和期望锚无法由本地日志识别。
无OS密钥库/可信单调计数/持久CAS、掉电保证、目录祖先防护或多文件原子提交。

独立合成新旧私钥已删，五份公开签名真实独立验证，实际stock0 VM/WBC各2/2，
严格正反链、轮换、新旧签名、降版本、撤销、受众、分叉/重放/截断等。
Mac arm64实际原生严格7/238/42及空PATH/干净HOME，独立0700临时目录435字节0600
缓存记录仅新建，竞争有效签名分叉同版本AlreadyExists、原字节不变，实际同一受检
私有描述符读取及链/反例验证。精确哈希见英文。仅缓存证明，不是实际保护锚持久CAS、
掉电/祖先稳定、安全存储或安装。默认不需要OpenSSL等外部工具，维护者公开测试可选。

精确公开源码66c6a178具名冷根+trust同提交两条v3，lock ec704d21不变（完整哈希见英文），
显式stock0干净HOME与仅Git包校验PATH严格7/238/42，锁定API17/16与直接条目一致及
确定性Check通过。不重复冷原生执行；实际直接源码缓存证明见上。ProtectedCommitSupported=false。
[类型化保护锚/缓存提供者设计](docs/ProtectedAnchorProvider.md) 为方案，非已实现API。
