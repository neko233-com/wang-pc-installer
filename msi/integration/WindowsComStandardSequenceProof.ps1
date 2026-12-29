$ErrorActionPreference='Stop'
$fixture=Join-Path ([IO.Path]::GetTempPath()) ('WangMsiStandardFixture-'+[Guid]::NewGuid().ToString('N'))
$null=New-Item -ItemType Directory -Path $fixture
$fixture=(Resolve-Path -LiteralPath $fixture).Path
if(-not [IO.Path]::GetFileName($fixture).StartsWith('WangMsiStandardFixture-')){throw 'unexpected fixture'}
$cab=Join-Path $fixture 'payload.cab';$dbPath=Join-Path $fixture 'synthetic.msi';$codeIn=Join-Path $fixture 'code-in.idt';$codeOut=Join-Path $fixture 'code-out.idt'
$owned=New-Object 'System.Collections.Generic.List[object]'
function Own($o){if($null-ne$o){$owned.Add($o)};return $o}
function Release{for($i=$owned.Count-1;$i-ge 0;$i--){if([Runtime.InteropServices.Marshal]::IsComObject($owned[$i])){try{$null=[Runtime.InteropServices.Marshal]::FinalReleaseComObject($owned[$i])}catch{}}};$owned.Clear()}
function Call($o,$n,[object[]]$a){if($n-eq 'OpenDatabase'){return $o.OpenDatabase([string]$a[0],[int]$a[1])};if($n-eq 'SetStream'){return $o.SetStream([int]$a[0],[string]$a[1])};if($n-eq 'ReadStream'){return $o.ReadStream([int]$a[0],[int]$a[1],[int]$a[2])};$o.GetType().InvokeMember($n,[Reflection.BindingFlags]::InvokeMethod,$null,$o,$a)}
function Get-ComValue($o,$n,[object[]]$a){$o.GetType().InvokeMember($n,[Reflection.BindingFlags]::GetProperty,$null,$o,$a)}
function Set-ComValue($o,$n,[object[]]$a){$null=$o.GetType().InvokeMember($n,[Reflection.BindingFlags]::SetProperty,$null,$o,$a)}
function View($db,$sql){Own (Call $db 'OpenView' @($sql.Replace('~',[string][char]96)))}
function Ddl($db,$sql){$v=View $db $sql;$null=Call $v 'Execute' @();$null=Call $v 'Close' @()}
function Insert($db,$sql,[object[]]$row){$v=View $db $sql;$r=Own (Call $installer 'CreateRecord' @([int]$row.Count));for($i=0;$i-lt$row.Count;$i++){if($null-eq$row[$i]){continue};if($row[$i]-is[int]){Set-ComValue $r 'IntegerData' @([int]($i+1),[int]$row[$i])}else{Set-ComValue $r 'StringData' @([int]($i+1),[string]$row[$i])}};$null=Call $v 'Execute' @($r);$null=Call $v 'Close' @()}
function Scalar($db,$sql){$v=View $db $sql;$null=Call $v 'Execute' @();$r=Own (Call $v 'Fetch' @());if($null-eq$r){throw 'missing scalar'};$value=Get-ComValue $r 'StringData' @(1);$null=Call $v 'Close' @();return [string]$value}
function CountRows($db,$sql){$v=View $db $sql;$null=Call $v 'Execute' @();$n=0;while($true){$r=Call $v 'Fetch' @();if($null-eq$r){break};$owned.Add($r);$n++};$null=Call $v 'Close' @();return $n}
function Eq($a,$b,$label){if($a-cne$b){throw "Mismatch: $label"}}
function Ch([int[]]$p){return -join ($p|ForEach-Object{[char]$_})}
try{
$label=Ch @(0x957f,0x540d,0x79f0,0x5de5,0x5177);$vendor=Ch @(0x6d4b,0x8bd5,0x5382,0x5546);$dataName=(Ch @(0x6570,0x636e,0x6587,0x4ef6))+'.bin'
$hex='4d5343460000000075000000000000002c000000000000000301010003000000010000006500000001000000030000000000000000002100000020004631000000000003000000000021000000200046320005000000030000000000210000002000463300000000000800080000010200ff800d0a'
[byte[]]$bytes=for($i=0;$i-lt$hex.Length;$i+=2){[Convert]::ToByte($hex.Substring($i,2),16)}
[IO.File]::WriteAllBytes($cab,$bytes);Eq ((Get-FileHash -LiteralPath $cab -Algorithm SHA256).Hash.ToLowerInvariant()) 'ba64cfb76cb7b7798fc39f650a0f7a560a90f727deef0612adb6d4c7a4d52ad0' 'localized Wang CAB'
$crlf=[string][char]13+[char]10;[IO.File]::WriteAllText($codeIn,($crlf+$crlf+'936'+[char]9+'_ForceCodepage'+$crlf),[Text.Encoding]::ASCII)
$installer=Own (New-Object -ComObject WindowsInstaller.Installer);$db=Own (Call $installer 'OpenDatabase' @($dbPath,3))
$null=$db.Import($fixture,'code-in.idt')
foreach($sql in @(
'CREATE TABLE ~Property~ (~Property~ CHAR(72) NOT NULL, ~Value~ LONGCHAR NOT NULL LOCALIZABLE PRIMARY KEY ~Property~)',
'CREATE TABLE ~Directory~ (~Directory~ CHAR(72) NOT NULL, ~Directory_Parent~ CHAR(72), ~DefaultDir~ CHAR(255) NOT NULL LOCALIZABLE PRIMARY KEY ~Directory~)',
'CREATE TABLE ~Component~ (~Component~ CHAR(72) NOT NULL, ~ComponentId~ CHAR(38), ~Directory_~ CHAR(72) NOT NULL, ~Attributes~ SHORT NOT NULL, ~Condition~ CHAR(255), ~KeyPath~ CHAR(72) PRIMARY KEY ~Component~)',
'CREATE TABLE ~File~ (~File~ CHAR(72) NOT NULL, ~Component_~ CHAR(72) NOT NULL, ~FileName~ CHAR(255) NOT NULL LOCALIZABLE, ~FileSize~ LONG NOT NULL, ~Version~ CHAR(72), ~Language~ CHAR(20), ~Attributes~ SHORT, ~Sequence~ SHORT NOT NULL PRIMARY KEY ~File~)',
'CREATE TABLE ~Registry~ (~Registry~ CHAR(72) NOT NULL, ~Root~ SHORT NOT NULL, ~Key~ CHAR(255) NOT NULL LOCALIZABLE, ~Name~ CHAR(255) LOCALIZABLE, ~Value~ LONGCHAR LOCALIZABLE, ~Component_~ CHAR(72) NOT NULL PRIMARY KEY ~Registry~)',
'CREATE TABLE ~Media~ (~DiskId~ SHORT NOT NULL, ~LastSequence~ SHORT NOT NULL, ~DiskPrompt~ CHAR(64) LOCALIZABLE, ~Cabinet~ CHAR(255), ~VolumeLabel~ CHAR(32), ~Source~ CHAR(72) PRIMARY KEY ~DiskId~)',
'CREATE TABLE ~Feature~ (~Feature~ CHAR(38) NOT NULL, ~Feature_Parent~ CHAR(38), ~Title~ CHAR(64) LOCALIZABLE, ~Description~ CHAR(255) LOCALIZABLE, ~Display~ SHORT, ~Level~ SHORT NOT NULL, ~Directory_~ CHAR(72), ~Attributes~ SHORT NOT NULL PRIMARY KEY ~Feature~)',
'CREATE TABLE ~FeatureComponents~ (~Feature_~ CHAR(38) NOT NULL, ~Component_~ CHAR(72) NOT NULL PRIMARY KEY ~Feature_~, ~Component_~)',
'CREATE TABLE ~Shortcut~ (~Shortcut~ CHAR(72) NOT NULL, ~Directory_~ CHAR(72) NOT NULL, ~Name~ CHAR(128) NOT NULL LOCALIZABLE, ~Component_~ CHAR(72) NOT NULL, ~Target~ CHAR(72) NOT NULL, ~Arguments~ CHAR(255), ~Description~ CHAR(255) LOCALIZABLE, ~Hotkey~ SHORT, ~Icon_~ CHAR(72), ~IconIndex~ SHORT, ~ShowCmd~ SHORT, ~WkDir~ CHAR(72), ~DisplayResourceDLL~ CHAR(255), ~DisplayResourceId~ LONG, ~DescriptionResourceDLL~ CHAR(255), ~DescriptionResourceId~ LONG PRIMARY KEY ~Shortcut~)',
'CREATE TABLE ~RemoveFile~ (~FileKey~ CHAR(72) NOT NULL, ~Component_~ CHAR(72) NOT NULL, ~FileName~ CHAR(255) LOCALIZABLE, ~DirProperty~ CHAR(72) NOT NULL, ~InstallMode~ SHORT NOT NULL PRIMARY KEY ~FileKey~)',
'CREATE TABLE ~LaunchCondition~ (~Condition~ CHAR(255) NOT NULL, ~Description~ CHAR(255) NOT NULL LOCALIZABLE PRIMARY KEY ~Condition~)',
'CREATE TABLE ~Upgrade~ (~UpgradeCode~ CHAR(38) NOT NULL, ~VersionMin~ CHAR(20), ~VersionMax~ CHAR(20), ~Language~ CHAR(255), ~Attributes~ SHORT NOT NULL, ~Remove~ CHAR(255), ~ActionProperty~ CHAR(72) NOT NULL PRIMARY KEY ~UpgradeCode~, ~VersionMin~, ~VersionMax~, ~Language~, ~Attributes~)',
'CREATE TABLE ~CreateFolder~ (~Directory_~ CHAR(72) NOT NULL, ~Component_~ CHAR(72) NOT NULL PRIMARY KEY ~Directory_~, ~Component_~)',
'CREATE TABLE ~InstallExecuteSequence~ (~Action~ CHAR(72) NOT NULL, ~Condition~ CHAR(255), ~Sequence~ SHORT PRIMARY KEY ~Action~)'
)){Ddl $db $sql}
$product='{11111111-1111-4111-8111-111111111111}';$upgrade='{22222222-2222-4222-8222-222222222222}';$package='{33333333-3333-4333-8333-333333333333}'
$prop='INSERT INTO ~Property~ (~Property~,~Value~) VALUES (?,?)'
foreach($r in @(@('ProductCode',$product),@('UpgradeCode',$upgrade),@('ProductVersion','1.2.3'),@('ProductName',$label),@('Manufacturer',$vendor),@('ProductLanguage','2052'),@('SecureCustomProperties','WANGOLD;WANGNEWER'),@('REBOOT','ReallySuppress'))){Insert $db $prop $r}
$dir='INSERT INTO ~Directory~ (~Directory~,~Directory_Parent~,~DefaultDir~) VALUES (?,?,?)'
foreach($r in @(@('TARGETDIR',$null,'SourceDir'),@('LocalAppDataFolder','TARGETDIR','.'),@('INSTALLDIR','LocalAppDataFolder','LONGEX23|LongExample233'),@('ProgramMenuFolder','TARGETDIR','.'),@('MENUDIR','ProgramMenuFolder','LONGEX23|LongExample233'),@('DesktopFolder','TARGETDIR','.'))){Insert $db $dir $r}
$cs='INSERT INTO ~Component~ (~Component~,~ComponentId~,~Directory_~,~Attributes~,~KeyPath~) VALUES (?,?,?,?,?)'
$fs='INSERT INTO ~File~ (~File~,~Component_~,~FileName~,~FileSize~,~Attributes~,~Sequence~) VALUES (?,?,?,?,?,?)'
$rs='INSERT INTO ~Registry~ (~Registry~,~Root~,~Key~,~Name~,~Value~,~Component_~) VALUES (?,?,?,?,?,?)'
$fc='INSERT INTO ~FeatureComponents~ (~Feature_~,~Component_~) VALUES (?,?)'
Insert $db 'INSERT INTO ~Feature~ (~Feature~,~Title~,~Level~,~Attributes~) VALUES (?,?,?,?)' @('MainFeature',$label,1,0)
$guids=@('{55555555-5555-4555-8555-555555555555}','{66666666-6666-4666-8666-666666666666}','{77777777-7777-4777-8777-777777777777}');$names=@('LONGEX23.EXE|LongExample233.exe','Empty.txt',('DATA.BIN|'+$dataName));$aliases=@('LONGEX23.EXE','EMPTY.TXT','DATA.BIN');$sizes=@(3,0,5);$regKey='Software\WangInstaller\'+$upgrade
for($i=0;$i-lt3;$i++){$n=$i+1;$f="F$n";$c="C$n";$r="R$n";Insert $db $cs @($c,$guids[$i],'INSTALLDIR',260,$r);Insert $db $fs @($f,$c,$names[$i],[int]$sizes[$i],16896,[int]$n);Insert $db $rs @($r,1,$regKey,('file_'+$aliases[$i]),'1',$c);Insert $db $fc @('MainFeature',$c)}
Insert $db $cs @('StartMenuComponent','{44444444-4444-4444-8444-444444444444}','MENUDIR',260,'StartMenuMarker')
Insert $db $cs @('DesktopComponent','{88888888-8888-4888-8888-888888888888}','DesktopFolder',260,'DesktopMarker')
Insert $db $rs @('StartMenuMarker',1,$regKey,'shortcut_start_menu','1','StartMenuComponent')
Insert $db $rs @('DesktopMarker',1,$regKey,'shortcut_desktop','1','DesktopComponent')
Insert $db $fc @('MainFeature','StartMenuComponent');Insert $db $fc @('MainFeature','DesktopComponent')
$ss='INSERT INTO ~Shortcut~ (~Shortcut~,~Directory_~,~Name~,~Component_~,~Target~,~WkDir~) VALUES (?,?,?,?,?,?)'
Insert $db $ss @('StartMenuShortcut','MENUDIR',('LONGEX23|'+$label),'StartMenuComponent','[#F1]','INSTALLDIR')
Insert $db $ss @('DesktopShortcut','DesktopFolder',('LONGEX23|'+$label),'DesktopComponent','[#F1]','INSTALLDIR')
Insert $db 'INSERT INTO ~RemoveFile~ (~FileKey~,~Component_~,~DirProperty~,~InstallMode~) VALUES (?,?,?,?)' @('RemoveMenuDirectory','StartMenuComponent','MENUDIR',2)
$ls='INSERT INTO ~LaunchCondition~ (~Condition~,~Description~) VALUES (?,?)';Insert $db $ls @('Installed OR NOT WANGNEWER','Another same or newer product version is installed.');Insert $db $ls @('NOT SHORTFILENAMES','Long filename support is required.');Insert $db $ls @('NOT ALLUSERS','Only current user is supported.');Insert $db $ls @('NOT RollbackDisabled','Rollback must be enabled.')
$create='INSERT INTO ~CreateFolder~ (~Directory_~,~Component_~) VALUES (?,?)';Insert $db $create @('INSTALLDIR','C1');Insert $db $create @('MENUDIR','StartMenuComponent')
$actions=@('FindRelatedProducts','LaunchConditions','ValidateProductID','CostInitialize','FileCost','CostFinalize','InstallValidate','InstallInitialize','RemoveExistingProducts','ProcessComponents','UnpublishFeatures','RemoveRegistryValues','RemoveShortcuts','RemoveFiles','RemoveFolders','CreateFolders','InstallFiles','CreateShortcuts','WriteRegistryValues','RegisterUser','RegisterProduct','PublishFeatures','PublishProduct','InstallFinalize');$orders=@(25,100,700,800,900,1000,1400,1500,1510,1600,1800,2600,3200,3500,3600,3700,4000,4500,5000,6000,6100,6300,6400,6600)
for($i=0;$i-lt24;$i++){$condition=$null;if($i-eq0){$condition='NOT Installed'}elseif($i-eq8){$condition='NOT Installed AND WANGOLD'};Insert $db 'INSERT INTO ~InstallExecuteSequence~ (~Action~,~Condition~,~Sequence~) VALUES (?,?,?)' @($actions[$i],$condition,[int]$orders[$i])}
Insert $db 'INSERT INTO ~Media~ (~DiskId~,~LastSequence~,~Cabinet~) VALUES (?,?,?)' @(1,3,'#WangPayload.cab')
$us='INSERT INTO ~Upgrade~ (~UpgradeCode~,~VersionMin~,~VersionMax~,~Attributes~,~ActionProperty~) VALUES (?,?,?,?,?)';Insert $db $us @($upgrade,$null,'1.2.3',0,'WANGOLD');Insert $db $us @($upgrade,'1.2.3',$null,258,'WANGNEWER')
$v=View $db 'INSERT INTO ~_Streams~ (~Name~,~Data~) VALUES (?,?)';$r=Own (Call $installer 'CreateRecord' @(2));Set-ComValue $r 'StringData' @(1,'WangPayload.cab');$null=Call $r 'SetStream' @(2,$cab);$null=Call $v 'Execute' @($r);$null=Call $v 'Close' @()
$si=Own (Get-ComValue $db 'SummaryInformation' @(20));Set-ComValue $si 'Property' @(1,936)
foreach($pair in @(@(2,'Installation Database'),@(3,$label),@(4,$vendor),@(7,'x64;2052'),@(9,$package),@(14,500),@(15,10),@(18,'Wang synthetic fixture'),@(19,0))){Set-ComValue $si 'Property' @([int]$pair[0],$pair[1])}
$null=Call $si 'Persist' @();$null=Call $db 'Commit' @();Release
$installer=Own (New-Object -ComObject WindowsInstaller.Installer);$db=Own (Call $installer 'OpenDatabase' @($dbPath,0))
$null=$db.Export('_ForceCodepage',$fixture,'code-out.idt')
$lines=[IO.File]::ReadAllLines($codeOut,[Text.Encoding]::ASCII);Eq $lines[0] '' 'blank first';Eq $lines[1] '' 'blank second';Eq $lines[2] ('936'+[char]9+'_ForceCodepage') 'actual DB codepage';for($i=3;$i-lt$lines.Length;$i++){Eq $lines[$i] '' 'codepage trailing data'}
Eq (Scalar $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''ProductName''') $label 'Chinese product'
Eq (Scalar $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''Manufacturer''') $vendor 'Chinese vendor'
Eq (Scalar $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''ProductLanguage''') '2052' 'Product language'
Eq (Scalar $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''ProductCode''') $product 'product identity'
Eq (Scalar $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''UpgradeCode''') $upgrade 'upgrade identity'
Eq (Scalar $db 'SELECT ~DefaultDir~ FROM ~Directory~ WHERE ~Directory~=''INSTALLDIR''') 'LONGEX23|LongExample233' 'long folder'
Eq (Scalar $db 'SELECT ~FileName~ FROM ~File~ WHERE ~File~=''F1''') $names[0] 'long exe'
Eq (Scalar $db 'SELECT ~FileName~ FROM ~File~ WHERE ~File~=''F3''') $names[2] 'Chinese file'
Eq (Scalar $db 'SELECT ~Attributes~ FROM ~File~ WHERE ~File~=''F1''') '16896' 'vital compressed'
foreach($id in @('StartMenuShortcut','DesktopShortcut')){Eq (Scalar $db ("SELECT ~Name~ FROM ~Shortcut~ WHERE ~Shortcut~='"+$id+"'")) ('LONGEX23|'+$label) 'Chinese shortcut';Eq (Scalar $db ("SELECT ~Target~ FROM ~Shortcut~ WHERE ~Shortcut~='"+$id+"'")) '[#F1]' 'shortcut target'}
Eq (Scalar $db 'SELECT ~Directory_~ FROM ~Shortcut~ WHERE ~Shortcut~=''StartMenuShortcut''') 'MENUDIR' 'menu'
Eq (Scalar $db 'SELECT ~Directory_~ FROM ~Shortcut~ WHERE ~Shortcut~=''DesktopShortcut''') 'DesktopFolder' 'desktop'
Eq (Scalar $db 'SELECT ~KeyPath~ FROM ~Component~ WHERE ~Component~=''StartMenuComponent''') 'StartMenuMarker' 'menu keypath'
Eq (Scalar $db 'SELECT ~KeyPath~ FROM ~Component~ WHERE ~Component~=''DesktopComponent''') 'DesktopMarker' 'desktop keypath'
Eq (CountRows $db 'SELECT ~Registry~ FROM ~Registry~ WHERE ~Root~=1') 5 'HKCU rows';Eq (CountRows $db 'SELECT ~File~ FROM ~File~') 3 'file rows';Eq (CountRows $db 'SELECT ~Component~ FROM ~Component~') 5 'components';Eq (CountRows $db 'SELECT ~Shortcut~ FROM ~Shortcut~') 2 'shortcuts'
Eq (Scalar $db 'SELECT ~DirProperty~ FROM ~RemoveFile~') 'MENUDIR' 'remove own menu only'
Eq (CountRows $db 'SELECT ~Condition~ FROM ~LaunchCondition~ WHERE ~Condition~=''NOT SHORTFILENAMES''') 1 'long condition';Eq (CountRows $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''ALLUSERS''') 0 'per user'
$si=Own (Get-ComValue $db 'SummaryInformation' @(0));Eq (Get-ComValue $si 'Property' @(1)) 936 'summary codepage';Eq (Get-ComValue $si 'Property' @(3)) $label 'summary Chinese';Eq (Get-ComValue $si 'Property' @(4)) $vendor 'summary vendor';Eq (Get-ComValue $si 'Property' @(7)) 'x64;2052' 'summary language';Eq (Get-ComValue $si 'Property' @(9)) $package 'package identity'
$v=View $db 'SELECT ~Data~ FROM ~_Streams~ WHERE ~Name~=''WangPayload.cab''';$null=Call $v 'Execute' @();$r=Own (Call $v 'Fetch' @());Eq (Get-ComValue $r 'DataSize' @(1)) 117 'stream size';$bstr=Call $r 'ReadStream' @(1,117,1);[byte[]]$actual=foreach($ch in ([string]$bstr).ToCharArray()){[byte][int]$ch};Eq (([BitConverter]::ToString($actual)).Replace('-','').ToLowerInvariant()) $hex 'exact CAB readback';$null=Call $v 'Close' @()
Eq (CountRows $db 'SELECT ~Name~ FROM ~_Tables~') 14 'exact table count'
Eq (CountRows $db 'SELECT ~Name~ FROM ~_Tables~ WHERE ~Name~=''CustomAction'' OR ~Name~=''InstallUISequence''') 0 'no custom/UI actions'
Eq (CountRows $db 'SELECT ~Directory_~ FROM ~CreateFolder~') 2 'owned folders';Eq (Scalar $db 'SELECT ~Component_~ FROM ~CreateFolder~ WHERE ~Directory_~=''INSTALLDIR''') 'C1' 'install folder key';Eq (Scalar $db 'SELECT ~Component_~ FROM ~CreateFolder~ WHERE ~Directory_~=''MENUDIR''') 'StartMenuComponent' 'menu folder key'
Eq (Scalar $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''REBOOT''') 'ReallySuppress' 'no auto reboot'
Eq (CountRows $db 'SELECT ~Condition~ FROM ~LaunchCondition~') 4 'launch conditions';Eq (CountRows $db 'SELECT ~Condition~ FROM ~LaunchCondition~ WHERE ~Condition~=''NOT ALLUSERS''') 1 'per-user condition';Eq (CountRows $db 'SELECT ~Condition~ FROM ~LaunchCondition~ WHERE ~Condition~=''NOT RollbackDisabled''') 1 'rollback required'
$v=View $db 'SELECT ~Action~,~Condition~,~Sequence~ FROM ~InstallExecuteSequence~ ORDER BY ~Sequence~';$null=Call $v 'Execute' @();for($i=0;$i-lt24;$i++){$r=Own (Call $v 'Fetch' @());if($null-eq$r){throw 'missing action'};Eq (Get-ComValue $r 'StringData' @(1)) $actions[$i] 'action';Eq (Get-ComValue $r 'IntegerData' @(3)) $orders[$i] 'order';if($i-eq0){Eq (Get-ComValue $r 'StringData' @(2)) 'NOT Installed' 'find condition'}elseif($i-eq8){Eq (Get-ComValue $r 'StringData' @(2)) 'NOT Installed AND WANGOLD' 'upgrade condition'}else{Eq (Get-ComValue $r 'IsNull' @(2)) $true 'SQL null condition'}};if($null-ne(Call $v 'Fetch' @())){throw 'extra action'};$null=Call $v 'Close' @()
[byte[]]$header=[IO.File]::ReadAllBytes($dbPath)[0..7];Eq ([BitConverter]::ToString($header)) 'D0-CF-11-E0-A1-B1-1A-E1' 'compound database'
"STANDARD SEQUENCE MSI COM READBACK PASS 14 tables 24 actions 22 NULLs 2 owned folders codepage936 language2052, long exe/folder, exact Chinese rows+summary, 3 files 5 components 5 HKCU 2 shortcuts CAB117; no install"
"MSI length=$((Get-Item -LiteralPath $dbPath).Length) SHA256=$((Get-FileHash -LiteralPath $dbPath -Algorithm SHA256).Hash.ToLowerInvariant())"
}finally{
Release;[GC]::Collect();[GC]::WaitForPendingFinalizers()
foreach($path in @($dbPath,$cab,$codeIn,$codeOut)){if(Test-Path -LiteralPath $path){Remove-Item -LiteralPath $path -Force}}
if((Get-ChildItem -LiteralPath $fixture -Force|Measure-Object).Count-eq 0){Remove-Item -LiteralPath $fixture; 'Owned fixture cleaned'}else{Write-Warning 'Unexpected fixture contents; not recursively removed'}
}
