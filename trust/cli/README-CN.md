# wang-pc-installer-preview

独立可选签名Agent CLI，同仓根installer+trust精确锁，根CLI仍形状只读。
真实验签调用纯StageOnly/GenerationPlan/ActivationIntent/RecoveryAssessment。
官方显式CWANG=0，无用户外部C工具链/库，不实际安装、写入、启动、停用、保护CAS或权限提升。

只返回一个JSON，schema wang-installer-preview/1。退出0＝计算预览或已识别分类（分裂状态
也可识别但不授权执行）；2用法/重复未知缺失超限；3规范输入/摘要/签名/策略/所有权/
恢复拒绝；4未显式dry-run、尝试执行或验签不可用。始终dryRun=true、
independentAuthorityRequired=true，executionSupported/protectedCommitSupported/
protectedAuthorityVerified/physicalStageVerified/actionsPerformed/launchAllowed全部false。
期望摘要/版本必须来自独立保护权威，不能对不受信本地文件计算哈希后声称权威已保护。
观察文件仅调用者计划信息，返回摘要非实际文件/进程验证。

严格具名参数、顺序任意但值紧跟选项，--dry-run必须；最多40参数各4096字符，当前授权范围
受检持有普通无跟随文件、前后长度/UTF8检查；候选196608、回执196736、观察524288、
锚/下限记录9000、意图2048字节，JSON<=512KiB，版本用十进制字符串。无扫描、部分读、
真实签名私钥或同大小写入不可变保证。

- stage-preview：install/repair/update，真实当前签名，可高于下限仅暂存预览；
  返回候选新代次/回执/版本、是否需下限提升及阶段步骤、计划哈希。
- generation-preview：install/repair/update/uninstall，变更激活预览必须签名保护下限
  等于发行版本，返回新回执/根计划/代次/步骤/回滚意图，no-op无步骤。
  uninstall禁止候选/key/签名，仅独立期望旧回执及观察。
- intent-preview：额外--target-key-id、--target-signature-hex，提升下限须--floor-record。
  返回前后锚/回执、可选无活动回执、规范意图及哈希。不会持久化或CAS。
- recovery-preview：独立期望意图/观察锚/回执摘要；可选报告暂存清单摘要仅诊断。
  分类前/已暂存/下限分裂/错序激活/无活动/目标/未知，始终复验且不重放、不启动。
  低下限旧回执禁止启动，分裂需组合权威或独立保护无活动后新授权意图。
- 完整命令示例和参数见英文。PreviewCommand(args:[string])->PreviewResult返回JSON及退出码，
  不打印；原生main打印单JSON。无需额外shell/运行时。

实际显式stock0严格7模块262函数49结构，语法VM/WBC各2/2（早期导入main未执行，已拆分
纯命令模块后通过），Mac arm64实际原生空PATH/干净HOME。独立Python测试38/38使用公开合成
v1/v2/下限签名，参数乱序/非法/重复/错误摘要/缺失文件/软链/非法UTF8/超限、暂存/更新安装
修复卸载no-op、组合意图及各恢复边界，路径带空格，每次调用前后完整自有输入树逐字节
摘要不变。测试脚本自行保存意图作为后续输入，CLI无写入或动作。精确二进制哈希见英文。
不代表Windows实际运行、Linux安装器或受保护权威。Python为可选维护者独立测试，非默认
运行依赖。外部Git允许获取/校验精确依赖，禁止隐藏外部编译器回退。

可选同目录sh/PS1/CMD包装仅调用精确兄弟原生可执行并传参/退出码，无权限/提供者切换；Mac真实空格路径sh help+有效签名暂存2/2、输入树不变，sh语法与PS1解析通过；CMD静态，未宣称Windows包装实际执行。直接使用二进制无需shell。

精确公开源码258cce7具名冷消费preview、根installer及trust同提交v3三条，lock ac9aaa35不变
（完整哈希见英文）。普通入口import preview后调用PreviewCommand，显式stock0严格8/263/49，
干净HOME与仅Git包校验PATH构造Mac arm64原生，实际冷二进制空PATH/自有HOME运行外部38/38，
每次调用输入树不变，无动作/保护权威。锁定API2/2与直接条目一致及确定性Check。

Windows后续实际拒绝：精确冷preview锁ac9aaa35、官方core a48710b2/compiler7d276614、
显式CWANG=0、干净HOME及仅Git包校验PATH，x86_64-pc-windows-msvc构建exit1
stock Windows Ed25519 PE: fixed user slot capacity exceeded。未产生输出目录/PE/COFF，
不运行Wine、不物理传输、不外部工具或回退、不宣称Windows包装运行。固定Ed-only RX/RO/RW
各65536字节，RX预留16，容量拒绝早于17有限运行时导出验证。需可扩展PE段与重定位、
实际支持FS/JSON等所需运行时，不能假设扩容即完整；Mac对象大小不同ABI非Windows实测。
精确哈希见英文，不重复同构建。

## 机器可读Agent命令schema

独立调用schema或--schema返回确定性单JSON，contract wang-installer-preview/schema/1、
status schema_only及相同权威/物理/动作/启动全false；纯查询不需要输入或签名，拒绝额外
参数；实际预览仍强制--dry-run。四命令对象由解析器**同一参数准入表**生成，精确名称、
操作列表(恢复为空)、结果类型及选项{name,kind,required,requiredWhen,条件forbiddenWhen,
hexChars,maxInputBytes}；generation卸载禁止候选/签名/key，floor-record仅真实签名下限提升
才要求否则禁止，恢复报告暂存摘要仅诊断，intent目标签名必填。含参数/输入/JSON上限及
退出码含义，非任意argv执行器、提供者或权威。GUI/Agent可生成参数但仍需独立期望摘要。
显式stock0严格7/266/49、VM/WBC各3/3、实际Mac arm64原生空PATH/干净HOME，独立JSON
41/41包括两别名、多次输出逐字节一致、精确条件限制、非法额外参数，解析表重构后原预览
全部通过，每次输入树不变。精确新二进制哈希见英文；旧冷/包装事实仍为其精确旧二进制，
无新Windows或冷原生声明。
