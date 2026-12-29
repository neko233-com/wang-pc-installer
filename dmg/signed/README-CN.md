# wang-pc-installer-signed-dmg

独立可选子包：绑定真实发布者签名清单的macOS arm64 AOT DMG构造，复用同仓根、
dmg与trust精确锁定依赖。显式官方CWANG=0，无用户C工具链或外部库，不执行安装、
Apple代码签名或公证。

- CanonicalBundleInfo：根校验产品/数值版本/单一入口，精确五键XML
  （ID、入口、APPL、CFBundleVersion及CFBundleShortVersionString均精确清单版本）。
  不解释通用XML、实体/DTD、重复/额外键及不同格式。
- IsMacArm64Executable：128..1MiB薄小端arm64 ALL MH_EXECUTE、有界128命令/64KiB、
  不重叠文件段、精确macOS LC_BUILD_VERSION、唯一LC_MAIN位于可执行__TEXT,__text。
  拒绝fat、x64/arm64e、其他平台及恶意长度，不是完整加载器、代码安全或OS签名证明。
- CheckSignedBundle：调用方独立授权规范策略及期望最新策略版本，真实Ed签名、受众、
  最低版本、撤销验证，私有字节副本精确清单顺序/路径/大小/SHA、规范Info身份与版本/入口、
  arm64结构，单一.app/Contents、总数据1MiB与含目录32条。无调用者布尔信任。
- BuildSignedManifestDmg：相同预检后精确HFSX/APM UDIF构造，返回清单/策略/正文/
  原始/镜像摘要。publisher_manifest_verified仅是发布者清单及载荷验证，
  不代表OS对应用/镜像签名。ExecutionSupported始终false，失败无部分字节，
  调用者可变输出使用前复验摘要。无实际安装、trust持久化、回滚、系统登记、
  启动、OS签名、公证或Mac x64/WBC支持。

实际显式stock0 VM/WBC结构2/2，严格12模块376函数65结构，Mac arm64官方自带
Ed提供者核心495e8e7f。真实合成AOT应用296752字节，可重复构造逐字节一致，
从未执行。独立临时合成签名私钥已删除，六份公开签名均经独立验证；
真实有效清单通过，签名正确但ID、版本、入口、额外XML或架构冲突分别拒绝，
错误签名/载荷、撤销、低版本、过期策略均拒绝。实际Mac原生构造签名清单绑定镜像，
独立OS三段CRC与master有效、只读挂载Writable=false，真实Mach-O逐字节一致，
五键plist独立解析一致、唯一入口755、其他644；精确卸载，重复输出拒绝且哈希不变。
未执行或安装。精确哈希、可选独立维护者工具（非默认依赖）与边界见英文。

公开精确源码8bc789c7，冷具名获取4条同仓同提交v3 lock（根/dmg/trust/dmg/signed）、
不变lock哈希见英文。显式stock0严格12/376/65，干净HOME及仅Git包校验PATH构建原生，
实际Mac arm64冷消费在空PATH运行全部签名及标识正反例并输出与已只读挂载直源码
镜像逐字节一致，不重复挂载或执行/安装。锁定API8项/6双语审阅与直接源码一致，
确定性Check通过。

### 独立开发者临时启动证明

另经明确授权，精确已知无害合成marker fixture：公开签名文件、key ID、既有镜像与Mach-O
摘要固定，独立OpenSSL验证六份公开签名，OS三段CRC/master再次有效；只读挂载自有镜像，
精确复制三个声明载荷及权限到新的私有临时.app，不覆盖，独立解析五键plist，精确卸载后
直接调用复制后的唯一marker入口，空PATH/自有HOME/cwd、3秒限时，exit0且stdout精确
wang-signed-dmg-synthetic-marker换行、stderr空。原镜像/Mach-O不变、临时目录清理。
无LaunchServices/open、系统登记、安装、真实用户应用/密钥或OS签名/公证。
前面挂载验证均未启动；本次是独立开发fixture实际执行，不是托管安装生命周期。
脚本固定哈希、显式--execute-known-marker，拒绝任意文件身份，独立维护者工具非默认依赖。

### 真实GUI大小的签名布局准入（未发布镜像）

`PrepareSignedHfsx16` 按独立期望锚摘要/版本、发布者策略、实际Ed25519、身份/版本下限，
验证同一规范签名清单的HFSX16布局（声明<=12MiB及32条目，Mac arm64用户AOT），
检查规范Info声明大小及SHA，源读取为零。独立锚由外部可信保管提供，本地摘要不能代表保护提交。
`CheckSignedHfsx16` 重做全部验证，持有完整364字节Info以及最多65568字节实际Mach-O入口前缀，
读前后大小/关闭及arm64结构检查；完整入口SHA及资源文件均未验证，资源路径仅声明。
旧小入口1MiB帽不变。签名错误资源声明可以通过元数据限定检查，也不能获得发布或安装授权。
WholePayloadVerified/PublicationSupported/ExecutionSupported/ProtectedCommitSupported均false，
后续每个文件完整SHA、新只写发布与独立保护状态仍待完成。

独立维护者合成临时密钥生成5个签名、销毁私钥并独立验证5个公开签名/3个锚；
实际已存在固定NotoSansSC、OFL及重建小合成AOT摘要，未复制字体。
同前16MiB布局，载荷10,860,788、原始16,809,984、镜像16,814,167字节。
Mac stock0原生strict12/430/83实际正例和5种拒绝：同大小错误Info、有效签名错误架构、
有效签名错误入口大小、缺少入口、路径数。故意签名错误资源SHA仍只作未验证声明（资源路径甚至不存在）。
VM/WBC新增各2/2、原身份各2/2；错误锚/版本下限/受众/签名/未签名篡改与签名错误Info拒绝。
自有小元数据和错误架构合成副本清理，无大镜像、实际应用执行、OS签名或安装。

### 实际完整签名GUI产物流（Mac普通new-only发布）

依赖公开Wang核心3f3aa825、精确stock0编译器b0b70e53。
VerifySignedHfsx16Stream复验独立期望锚/版本、签名/布局，将实际输出Info及Mach-O前缀SHA
绑定之前有界元数据检查，对每个声明文件逐窗计算完整SHA（空文件摘要亦检查），独立原始/镜像SHA，
实际CRC及规范尾部，强制独立期望镜像摘要；错误资源或镜像摘要拒绝，不写镜像。
PublishSignedHfsx16StreamNew同等完整验证，使用Mac arm64普通协作自有0700目录持有写入，
提交前摘要相等、目标不覆盖。提交前尝试精确清理但不保证同用户恶意修改下完全清理；
不确定提交后不重试/删除，检查提交/可见性/路径/警告。成功完整载荷验证true、提交/可见性/路径true、
durable=false、执行/保护提交false。发布者清单签名与实际文件完整性，不是OS签名、公证、安装或受保护激活。

实际Mac stock0原生12/441/85，空PATH/干净HOME，真实固定10,559,284字节字体+4388字节OFL、
精确小合成app与Info。验证模式完整流成功，签名错误资源SHA和错误期望镜像拒绝，无输出。
实际仅写一个16,814,167字节DMG，不覆盖，重复目标拒绝，无未提交阶段残余；四个输入独立SHA前后不变。
原始SHA `933640c0e68986f2e99f72e114dd5519931260d31b3d5781895d9af7dc47d85c`，
实际镜像SHA `4f56826a54f69e9a2d5fbc09e804390bab0f70602fff1768d79e4612d68a3466` 与独立虚拟oracle完全一致。
独立实际文件SHA/CRC/UDIF，三段7101098c/66ac5588/6bf8130a、master e4508472，
维护者macOS hdiutil verify全通过，UDRO；仅一次只读/不浏览/不自动打开挂载，实际四文件SHA/大小/模式、
唯一入口0755其余0644及目录0755，卸载精确返回设备，镜像SHA不变，自有镜像及小暂存清理。
未运行应用、无OS签名/登记/安装或保护提交。VM/WBC仅新增前置拒绝各1/1，无大解释执行或其他运行目标声明。
