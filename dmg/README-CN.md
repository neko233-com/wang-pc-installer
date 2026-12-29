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
