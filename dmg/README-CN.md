# wang-pc-installer-dmg

纯 Wang 真实 UDIF v4 原始容器，不是修改 ZIP 后缀。输入调用方已生成的512字节对齐
原始扇区，最大8380416字节、输出≤8MiB；没有创建文件系统、压缩、加密或安装。
`apm-device` 严格有界 APM（DDM 512/2048、≤32个连续映射、只支持分区表/HFS/HFSX/空闲），
每区 RAW run 和终止符、CRC32/master、真实 koly/blkx/mish；原始字节完全保留。
普通 device/partition 单RAW区仅窄格式，不声称旧版OS兼容，APM必须显式选择。
InspectRawUdif 仅验证本库精确规范格式和校验，不通用XML或解压缩；Extract 失败无部分结果。

实际显式CWANG=0 VM/WBC各4/4，独立黄金向量。Mac arm64 stock0 native纯Wang实际输出
926389字节UDRO，原始HFS测试镜像921600字节（仅维护者可选原生OS工具生成自己的测试输入，
不是用户依赖）；重复发布拒绝覆盖。Apple hdiutil实际各区CRC/master验证VALID，diskutil识别UDRO。
真实只读/nobrowse/noautoopen挂载在自有临时目录，.app的Info.plist、资源、可执行文件字节一致，
权限644/644/755，Writable=false，未执行任何app，已精确卸载该临时磁盘，镜像哈希不变。
纯HFS文件系统生成、托管.app安装/修复/卸载、签名验证与公证仍分别待实现；不是实际安装器验收。
英文含确切哈希和复现命令。[English](README.md)

## 新增纯 Wang HFSX v5 构造

`BuildHfsxRaw(volumeName, entries)` 按 Apple TN1150 构造真实区分大小写 HFSX v5，
固定2MiB卷加64扇区APM，原始2,129,920字节；不读取宿主目录、不依赖外部文件系统构造器。
4096字节分配块、位图、空扩展溢出B树、目录头和单排序叶节点、文件/文件夹及线程记录、
连续数据区、主/备用卷头。父级必须为根(-1)或前置目录下标，1..32条、总数据<=1MiB、
ASCII名称<=64/卷名<=31字节，拒绝大小写别名、路径分隔符与点开头名称。普通文件644或755、
目录755、支持空文件；失败无部分Raw。调用 `BuildRawUdif(raw,"apm-device")`。
不支持通用Unicode/软硬链/扩展属性/ACL/资源叉/日志/压缩/稀疏/签名或安装；
调用者提供文件字节，不代表清单已受信。
显式stock0纯VM/WBC各2/2，Mac arm64实际原生在空PATH及干净HOME下生成，
独立OS UDRO校验所有三段CRC及master，精确只读未挂载切片 fsck_hfs -fn exit0，
另行只读挂载Writable=false、四个文件含空文件字节及权限644/755和目录755完全一致；
不执行应用、不安装，精确卸载，重复写入AlreadyExists且镜像哈希不变。
与历史OS makehybrid输入不同，此次原始文件系统和APM均由Wang生成。
精确哈希与边界见英文。独立维护者验证工具不属于构建/运行依赖。

## 精确清单绑定的小型macOS应用打包

`CheckManifestBundle` 轻量预检及 `BuildManifestDmg` 完整镜像构造，使用同仓根清单
（外部消费须锁定精确根+DMG），重解析规范清单并只接受macOS AOT、单一.app/Contents、
完全一致有序路径/数量/复制后大小及SHA256，<=1MiB总数据及32投影条目（含目录）；
要求非空Info.plist与声明入口，唯一入口755，其余文件644，目录755。
无额外载荷、隐式文件扫描或部分输出。预检不分配卷，构造另验卷名/几何；
独立输出字节可由调用者修改，使用前复验摘要。成功仅`payload_integrity_only`，
不是发布者验证，不解析Mach-O目标/Info.plist语义、签名、公证或安装执行。
显式stock0预检/拒绝VM/WBC各2/2、strict 9/353/59；初始完整解释器镜像校验超出限定时间，
不宣称完整VM/WBC镜像。实际Mac arm64原生空PATH/干净HOME构造，精确清单及镜像哈希见英文，
独立OS所有三段CRC/master校验有效，新镜像只读挂载四个字节/权限及空文件验证，
精确卸载、重复输出AlreadyExists不改哈希、不执行/安装。信任子库独立真实Ed25519策略验证。

精确公开源码 `5530a6052b934b536e6d51048824d67dea414f22` 具名冷获取 DMG子包及
同提交根，v3两条、不变lock哈希见英文；显式stock0严格9/353/59，干净HOME及仅Git的
包校验PATH下构造Mac arm64原生，实际冷包在空PATH运行与直接源码镜像逐字节一致，
相同清单/原始/镜像哈希，不重复挂载或安装。锁定API17项/13双语审阅，
与直接源码一致并确定性Check通过。

### 真实GUI分发大小的有界配方（仅规划）

`PlanManifestHfsx16` 按规范macOS AOT清单生成固定16MiB HFSX v5、
64扇区APM及精确UDIF尺寸，声明总载荷<=12MiB、投影条目<=32，不分配整载荷或整镜像。
按元数据前缀、`NextHfsStreamWindow` 每次<=256KiB的有序区段、块填充与空闲区零、
精确备用512字节卷头及保留区零输出；空文件无区段。未来写入器重新验证每个文件摘要，配方不是授权。
`PrepareHfsx16UdifTail` 重算配方，结合实际DDM/APM CRC与声明卷CRC验证组合，
格式化三段UDIF XML/koly尾部。组合一致不代表真实卷字节或原始SHA验证。
WholePayloadVerified、DigestVerified、PublicationSupported均false；未生成/发布大镜像，
增量SHA256、持有描述符new-only写入、独立镜像验证及签名应用身份仍待完成。
实际Mac arm64 stock0纯原生、空PATH/干净HOME、41个持有字体窗口及OFL授权文件，
10,559,284字节字体及4388字节授权，独立整文件SHA前后不变，不复制、不挂载、不启动。
声明载荷10,860,788字节含过去合成应用元数据（本次未复读）、原始16,809,984、
镜像16,814,167、尾部4183字节。VM/WBC新增3/3各自通过，既有RawUdif/ApmUdif各2/2。
英文原始回执含编译器、二进制、清单及布局精确摘要；无真正大镜像、发布者或托管安装证明。

独立维护者虚拟完整流golden：stock0重新编译精确合成无害应用（不运行），
原生Wang配方/尾部探针 strict9/272/55；Python逐窗读取四个精确文件、补零并将16.8MB虚拟镜像流
直接写入独立SHA/CRC状态，不产生任何镜像文件。原始SHA
`933640c0e68986f2e99f72e114dd5519931260d31b3d5781895d9af7dc47d85c`，
镜像虚拟SHA `4f56826a54f69e9a2d5fbc09e804390bab0f70602fff1768d79e4612d68a3466`，
原始CRC3db5fc58、三段CRC7101098c/66ac5588/6bf8130a、master e4508472，
实际Wang尾部经独立XML/koly/blkx校验；四个载荷SHA/大小均匹配。
`integration/VirtualLargeStream.py` 只允许精确已知配方探针二进制摘要。
不复制字体、不生成/挂载镜像、不启动应用；Wang验证及发布标记仍false，原生流式写入待实现。

### 原生Wang消耗式块游标

`OpenHfsx16Stream` 私有重算规范配方，复制有序文件读取路径；`Next(expectedOffset)`
每次<=256KiB、返回独立字节副本，依次元数据、文件、填充零、备用头和尾部。
每个文件保持一个读取描述符，读前后精确大小与短读拒绝，空文件也检查并关闭。
过期偏移拒绝且无字节、不移动；源错误关闭并终止，未完成须显式Abort，不支持重放/崩溃恢复。
Receipt原始完成后给实际CRC；PrepareTail须两个CRC与内部计算相等，原始SHA仅调用方声明，
一次性尾部；无完整SHA/签名信任/发布证明，同大小并发修改不保证检测。
实际Mac arm64 stock0原生10/375/67，74原始块（45文件、27零、元数据与备用头），
5个精确样本SHA、原始CRC3db5fc58/卷CRC6bf8130a、尾部精确SHA、16,814,167字节总输出计数均与独立
虚拟oracle一致。源路径列表修改、重放、错误尾部CRC/SHA形状、重复尾部、EOF、缺少源/大小错误、取消实际测试。
四个输入独立整SHA前后不变，仅暂存自有小Info/合成app（未执行），不复制字体或写大镜像，清理完成。
VM/WBC新增各2/2；无大解释执行、写入发布或安装声明。WholePayloadVerified/PublicationSupported仍false。
