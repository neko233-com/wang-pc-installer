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
