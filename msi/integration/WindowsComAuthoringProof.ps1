# Maintainer-only Windows COM authoring feasibility; never installs.
$ErrorActionPreference='Stop'
$fixture=Join-Path ([IO.Path]::GetTempPath()) ('WangMsiAuthoringFixture-'+[Guid]::NewGuid().ToString('N'))
$null=New-Item -ItemType Directory -Path $fixture
$fixture=(Resolve-Path -LiteralPath $fixture).Path
if(-not ([IO.Path]::GetFileName($fixture).StartsWith('WangMsiAuthoringFixture-'))){throw 'unexpected fixture directory'}
$cabPath=Join-Path $fixture 'payload.cab'; $dbPath=Join-Path $fixture 'synthetic.msi'
$objects=New-Object 'System.Collections.Generic.List[object]'
function Call-Com($obj,[string]$name,[object[]]$argsList){try{if($name -eq 'OpenDatabase'){return $obj.OpenDatabase([string]$argsList[0],[int]$argsList[1])};if($name -eq 'SetStream'){return $obj.SetStream([int]$argsList[0],[string]$argsList[1])};if($name -eq 'ReadStream'){return $obj.ReadStream([int]$argsList[0],[int]$argsList[1],[int]$argsList[2])};$obj.GetType().InvokeMember($name,[Reflection.BindingFlags]::InvokeMethod,$null,$obj,$argsList)}catch{throw "COM method $name failed: $($_.Exception.Message)"}}
function Get-Com($obj,[string]$name,[object[]]$argsList){$obj.GetType().InvokeMember($name,[Reflection.BindingFlags]::GetProperty,$null,$obj,$argsList)}
function Set-Com($obj,[string]$name,[object[]]$argsList){$null=$obj.GetType().InvokeMember($name,[Reflection.BindingFlags]::SetProperty,$null,$obj,$argsList)}
function Own($obj){if($null -ne $obj){$objects.Add($obj)};return $obj}
function Release-All{for($i=$objects.Count-1;$i-ge 0;$i--){if([Runtime.InteropServices.Marshal]::IsComObject($objects[$i])){try{$null=[Runtime.InteropServices.Marshal]::FinalReleaseComObject($objects[$i])}catch{}}};$objects.Clear()}
function Open-View($db,[string]$sql){Own (Call-Com $db 'OpenView' @($sql.Replace('~',[string][char]96)))}
function Exec-DDL($db,[string]$sql){$v=Open-View $db $sql;$null=Call-Com $v 'Execute' @();$null=Call-Com $v 'Close' @()}
function Insert-Row($db,[string]$sql,[object[]]$row){$v=Open-View $db $sql;$r=Own (Call-Com $installer 'CreateRecord' @([int]$row.Count));for($i=0;$i-lt $row.Count;$i++){if($null-eq $row[$i]){continue};if($row[$i]-is [int]){Set-Com $r 'IntegerData' @([int]($i+1),[int]$row[$i])}else{Set-Com $r 'StringData' @([int]($i+1),[string]$row[$i])}};$null=Call-Com $v 'Execute' @($r);$null=Call-Com $v 'Close' @()}
function Scalar-String($db,[string]$sql){$v=Open-View $db $sql;$null=Call-Com $v 'Execute' @();$r=Own (Call-Com $v 'Fetch' @());if($null-eq $r){throw 'missing scalar'};$value=Get-Com $r 'StringData' @(1);$null=Call-Com $v 'Close' @();return [string]$value}
function Count-Rows($db,[string]$sql){$v=Open-View $db $sql;$null=Call-Com $v 'Execute' @();$n=0;while($true){$r=Call-Com $v 'Fetch' @();if($null-eq $r){break};$objects.Add($r);$n++};$null=Call-Com $v 'Close' @();return $n}
function Equal($a,$b,[string]$label){if($a-cne $b){throw "Mismatch: $label"}}
try{
$hex='4d5343460000000075000000000000002c000000000000000301010003000000010000006500000001000000030000000000000000002100000020004631000000000003000000000021000000200046320005000000030000000000210000002000463300000000000800080000010200ff800d0a'
[byte[]]$bytes=for($i=0;$i-lt $hex.Length;$i+=2){[Convert]::ToByte($hex.Substring($i,2),16)}
[IO.File]::WriteAllBytes($cabPath,$bytes)
Equal ((Get-FileHash -LiteralPath $cabPath -Algorithm SHA256).Hash.ToLowerInvariant()) 'ba64cfb76cb7b7798fc39f650a0f7a560a90f727deef0612adb6d4c7a4d52ad0' 'stock Wang CAB'
$installer=Own (New-Object -ComObject WindowsInstaller.Installer)
$db=Own (Call-Com $installer 'OpenDatabase' @($dbPath,3))
foreach($sql in @(
'CREATE TABLE ~Property~ (~Property~ CHAR(72) NOT NULL, ~Value~ LONGCHAR NOT NULL LOCALIZABLE PRIMARY KEY ~Property~)',
'CREATE TABLE ~Directory~ (~Directory~ CHAR(72) NOT NULL, ~Directory_Parent~ CHAR(72), ~DefaultDir~ CHAR(255) NOT NULL LOCALIZABLE PRIMARY KEY ~Directory~)',
'CREATE TABLE ~Component~ (~Component~ CHAR(72) NOT NULL, ~ComponentId~ CHAR(38), ~Directory_~ CHAR(72) NOT NULL, ~Attributes~ SHORT NOT NULL, ~Condition~ CHAR(255), ~KeyPath~ CHAR(72) PRIMARY KEY ~Component~)',
'CREATE TABLE ~File~ (~File~ CHAR(72) NOT NULL, ~Component_~ CHAR(72) NOT NULL, ~FileName~ CHAR(255) NOT NULL LOCALIZABLE, ~FileSize~ LONG NOT NULL, ~Version~ CHAR(72), ~Language~ CHAR(20), ~Attributes~ SHORT, ~Sequence~ SHORT NOT NULL PRIMARY KEY ~File~)',
'CREATE TABLE ~Registry~ (~Registry~ CHAR(72) NOT NULL, ~Root~ SHORT NOT NULL, ~Key~ CHAR(255) NOT NULL LOCALIZABLE, ~Name~ CHAR(255) LOCALIZABLE, ~Value~ LONGCHAR LOCALIZABLE, ~Component_~ CHAR(72) NOT NULL PRIMARY KEY ~Registry~)',
'CREATE TABLE ~Media~ (~DiskId~ SHORT NOT NULL, ~LastSequence~ SHORT NOT NULL, ~DiskPrompt~ CHAR(64) LOCALIZABLE, ~Cabinet~ CHAR(255), ~VolumeLabel~ CHAR(32), ~Source~ CHAR(72) PRIMARY KEY ~DiskId~)',
'CREATE TABLE ~Upgrade~ (~UpgradeCode~ CHAR(38) NOT NULL, ~VersionMin~ CHAR(20), ~VersionMax~ CHAR(20), ~Language~ CHAR(255), ~Attributes~ LONG NOT NULL, ~Remove~ CHAR(255), ~ActionProperty~ CHAR(72) NOT NULL PRIMARY KEY ~UpgradeCode~, ~VersionMin~, ~VersionMax~, ~Language~, ~Attributes~)'
)){Exec-DDL $db $sql}
$product='{11111111-1111-4111-8111-111111111111}';$upgrade='{22222222-2222-4222-8222-222222222222}';$package='{33333333-3333-4333-8333-333333333333}'
$propSql='INSERT INTO ~Property~ (~Property~,~Value~) VALUES (?,?)'
foreach($p in @(@('ProductCode',$product),@('UpgradeCode',$upgrade),@('ProductVersion','1.0.0'),@('ProductName','Synthetic App'),@('Manufacturer','Test Vendor'),@('ProductLanguage','1033'),@('SecureCustomProperties','WANGOLD;WANGNEWER'))){Insert-Row $db $propSql $p}
$dirSql='INSERT INTO ~Directory~ (~Directory~,~Directory_Parent~,~DefaultDir~) VALUES (?,?,?)'
foreach($r in @(@('TARGETDIR',$null,'SourceDir'),@('LocalAppDataFolder','TARGETDIR','.'),@('INSTALLDIR','LocalAppDataFolder','MYAPP'),@('ProgramMenuFolder','TARGETDIR','.'),@('MENUDIR','ProgramMenuFolder','MYAPP'))){Insert-Row $db $dirSql $r}
$cs='INSERT INTO ~Component~ (~Component~,~ComponentId~,~Directory_~,~Attributes~,~KeyPath~) VALUES (?,?,?,?,?)'
$fs='INSERT INTO ~File~ (~File~,~Component_~,~FileName~,~FileSize~,~Attributes~,~Sequence~) VALUES (?,?,?,?,?,?)'
$rs='INSERT INTO ~Registry~ (~Registry~,~Root~,~Key~,~Name~,~Value~,~Component_~) VALUES (?,?,?,?,?,?)'
$guids=@('{55555555-5555-4555-8555-555555555555}','{66666666-6666-4666-8666-666666666666}','{77777777-7777-4777-8777-777777777777}')
$names=@('App.exe','Empty.txt','Data.bin');$sizes=@(3,0,5);$regKey='Software\WangInstaller\'+$upgrade
for($i=0;$i-lt 3;$i++){$n=$i+1;$f="F$n";$c="C$n";$r="R$n";Insert-Row $db $cs @($c,$guids[$i],'INSTALLDIR',260,$r);Insert-Row $db $fs @($f,$c,$names[$i],[int]$sizes[$i],16384,[int]$n);Insert-Row $db $rs @($r,1,$regKey,('file_'+$names[$i].ToUpperInvariant()),'1',$c)}
Insert-Row $db $cs @('ShortcutComponent','{44444444-4444-4444-8444-444444444444}','MENUDIR',260,'ShortcutMarker')
Insert-Row $db $rs @('ShortcutMarker',1,$regKey,'shortcut','1','ShortcutComponent')
Insert-Row $db 'INSERT INTO ~Media~ (~DiskId~,~LastSequence~,~Cabinet~) VALUES (?,?,?)' @(1,3,'#WangPayload.cab')
$us='INSERT INTO ~Upgrade~ (~UpgradeCode~,~VersionMin~,~VersionMax~,~Attributes~,~ActionProperty~) VALUES (?,?,?,?,?)'
Insert-Row $db $us @($upgrade,$null,'1.0.0',0,'WANGOLD');Insert-Row $db $us @($upgrade,'1.0.0',$null,258,'WANGNEWER')
$v=Open-View $db 'INSERT INTO ~_Streams~ (~Name~,~Data~) VALUES (?,?)';$r=Own (Call-Com $installer 'CreateRecord' @(2));Set-Com $r 'StringData' @(1,'WangPayload.cab');$null=Call-Com $r 'SetStream' @(2,$cabPath);$null=Call-Com $v 'Execute' @($r);$null=Call-Com $v 'Close' @()
$si=Own (Get-Com $db 'SummaryInformation' @(20))
foreach($pair in @(@(1,1252),@(2,'Installation Database'),@(3,'Synthetic App'),@(4,'Test Vendor'),@(7,'x64;1033'),@(9,$package),@(14,500),@(15,10),@(18,'Wang test fixture'),@(19,0))){Set-Com $si 'Property' @([int]$pair[0],$pair[1])}
$null=Call-Com $si 'Persist' @();$null=Call-Com $db 'Commit' @();Release-All
$installer=Own (New-Object -ComObject WindowsInstaller.Installer);$db=Own (Call-Com $installer 'OpenDatabase' @($dbPath,0))
Equal (Scalar-String $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''ProductCode''') $product 'ProductCode'
Equal (Scalar-String $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''UpgradeCode''') $upgrade 'UpgradeCode'
Equal (Scalar-String $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''ProductVersion''') '1.0.0' 'ProductVersion'
Equal (Count-Rows $db 'SELECT ~Value~ FROM ~Property~ WHERE ~Property~=''ALLUSERS''') 0 'per-user absent ALLUSERS'
Equal (Count-Rows $db 'SELECT ~File~ FROM ~File~') 3 'File rows'
Equal (Count-Rows $db 'SELECT ~Component~ FROM ~Component~') 4 'Component rows'
Equal (Count-Rows $db 'SELECT ~Registry~ FROM ~Registry~ WHERE ~Root~=1') 4 'HKCU marker rows'
Equal (Count-Rows $db 'SELECT ~UpgradeCode~ FROM ~Upgrade~') 2 'Upgrade rows'
Equal (Scalar-String $db 'SELECT ~Cabinet~ FROM ~Media~') '#WangPayload.cab' 'Media cabinet'
$si=Own (Get-Com $db 'SummaryInformation' @(0));Equal (Get-Com $si 'Property' @(9)) $package 'PackageCode';Equal (Get-Com $si 'Property' @(7)) 'x64;1033' 'Template';Equal (Get-Com $si 'Property' @(15)) 10 'WordCount'
$v=Open-View $db 'SELECT ~Data~ FROM ~_Streams~ WHERE ~Name~=''WangPayload.cab''';$null=Call-Com $v 'Execute' @();$r=Own (Call-Com $v 'Fetch' @());Equal (Get-Com $r 'DataSize' @(1)) 117 'stream size'
$bstr=Call-Com $r 'ReadStream' @(1,117,1);[byte[]]$actual=foreach($ch in ([string]$bstr).ToCharArray()){[byte][int]$ch}
Equal (([BitConverter]::ToString($actual)).Replace('-','').ToLowerInvariant()) $hex 'exact embedded CAB bytes';$null=Call-Com $v 'Close' @()
[byte[]]$header=[IO.File]::ReadAllBytes($dbPath)[0..7];Equal ([BitConverter]::ToString($header)) 'D0-CF-11-E0-A1-B1-1A-E1' 'compound database signature'
"WINDOWS MSI COM AUTHORING READBACK PASS length=$((Get-Item -LiteralPath $dbPath).Length), CAB117, file3 component4 HKCU4 upgrade2 no ALLUSERS, no install"
"MSI db SHA256 $((Get-FileHash -LiteralPath $dbPath -Algorithm SHA256).Hash.ToLowerInvariant())"
}finally{
Release-All;[GC]::Collect();[GC]::WaitForPendingFinalizers()
foreach($path in @($dbPath,$cabPath)){if(Test-Path -LiteralPath $path){Remove-Item -LiteralPath $path -Force}}
if((Get-ChildItem -LiteralPath $fixture -Force|Measure-Object).Count-eq 0){Remove-Item -LiteralPath $fixture}else{Write-Warning 'Unexpected fixture contents; not recursively removed'}
}
