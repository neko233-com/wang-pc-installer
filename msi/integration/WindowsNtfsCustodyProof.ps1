$ErrorActionPreference='Stop'
$src=@'
using System;
using System.IO;
using System.Text;
using System.Security.Principal;
using System.Runtime.InteropServices;
public static class WangMsiAclFixture {
[StructLayout(LayoutKind.Sequential)] struct SA{public uint Length;public IntPtr Descriptor;public int Inherit;}
[StructLayout(LayoutKind.Sequential)] struct Id{public uint Attr,C0,C1,A0,A1,W0,W1,Volume,S0,S1,Links,High,Low;}
[DllImport("advapi32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern bool ConvertStringSecurityDescriptorToSecurityDescriptorW(string s,uint rev,out IntPtr sd,IntPtr size);
[DllImport("advapi32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern bool ConvertStringSidToSidW(string s,out IntPtr sid);
[DllImport("advapi32.dll",SetLastError=true)] static extern bool EqualSid(IntPtr a,IntPtr b);
[DllImport("advapi32.dll")] static extern bool IsValidSid(IntPtr s);
[DllImport("advapi32.dll")] static extern uint GetLengthSid(IntPtr s);
[DllImport("advapi32.dll")] static extern uint GetSecurityInfo(IntPtr h,int kind,uint flags,out IntPtr owner,out IntPtr group,out IntPtr dacl,out IntPtr sacl,out IntPtr sd);
[DllImport("advapi32.dll")] static extern bool GetSecurityDescriptorControl(IntPtr sd,out ushort flags,out uint rev);
[DllImport("advapi32.dll")] static extern bool GetAce(IntPtr acl,uint i,out IntPtr ace);
[DllImport("kernel32.dll")] static extern IntPtr LocalFree(IntPtr p);
[DllImport("kernel32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern bool CreateDirectoryW(string path,ref SA sa);
[DllImport("kernel32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern IntPtr CreateFileW(string path,uint access,uint share,IntPtr sa,uint create,uint flags,IntPtr template);
[DllImport("kernel32.dll",SetLastError=true)] static extern bool CloseHandle(IntPtr h);
[DllImport("kernel32.dll")] static extern uint GetFileType(IntPtr h);
[DllImport("kernel32.dll",SetLastError=true)] static extern bool GetFileInformationByHandle(IntPtr h,out Id id);
[DllImport("kernel32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern uint GetFinalPathNameByHandleW(IntPtr h,StringBuilder path,uint cap,uint flags);
[DllImport("kernel32.dll",CharSet=CharSet.Unicode,SetLastError=true)] static extern bool GetVolumeInformationByHandleW(IntPtr h,IntPtr name,uint nameSize,IntPtr serial,IntPtr max,IntPtr flags,StringBuilder fs,uint cap);
[DllImport("kernel32.dll",SetLastError=true)] static extern bool SetFileInformationByHandle(IntPtr h,int cls,ref byte info,uint n);
static void Need(bool condition,string stage){if(!condition)throw new Exception(stage+" code="+Marshal.GetLastWin32Error());}
static bool Valid(IntPtr h){return h!=IntPtr.Zero&&h.ToInt64()!=-1;}
static bool Same(Id a,Id b){return a.Volume==b.Volume&&a.High==b.High&&a.Low==b.Low;}
static void Close(ref IntPtr h){if(Valid(h)){Need(CloseHandle(h),"close");h=IntPtr.Zero;}}
static Id Check(IntPtr h,string path,IntPtr sid,bool directory){
 Need(Valid(h),"handle");Id id;Need(GetFileInformationByHandle(h,out id),"identity");
 Need(GetFileType(h)==1&&((id.Attr&0x10)!=0)==directory&&(id.Attr&(0x400|0x1000))==0&&(directory||id.Links==1)&&(id.High!=0||id.Low!=0),"identity flags");
 var final=new StringBuilder(4097);Need(GetFinalPathNameByHandleW(h,final,4097,0)==path.Length&&String.Equals(final.ToString(),path,StringComparison.Ordinal),"exact path");
 var fs=new StringBuilder(16);Need(GetVolumeInformationByHandleW(h,IntPtr.Zero,0,IntPtr.Zero,IntPtr.Zero,IntPtr.Zero,fs,16)&&fs.ToString()=="NTFS","NTFS");
 IntPtr owner,group,acl,sacl,sd;uint rc=GetSecurityInfo(h,1,5,out owner,out group,out acl,out sacl,out sd);
 try{Need(rc==0&&sd!=IntPtr.Zero&&owner!=IntPtr.Zero&&acl!=IntPtr.Zero&&IsValidSid(owner)&&EqualSid(owner,sid),"owner");
 ushort control;uint rev;Need(GetSecurityDescriptorControl(sd,out control,out rev)&&(!directory||(control&0x1000)!=0),"protected DACL");
 int size=(ushort)Marshal.ReadInt16(acl,2);Need(size>=16&&(ushort)Marshal.ReadInt16(acl,4)==1,"single ACE");
 IntPtr ace;Need(GetAce(acl,0,out ace)&&ace!=IntPtr.Zero,"ACE");long delta=ace.ToInt64()-acl.ToInt64();int aceSize=(ushort)Marshal.ReadInt16(ace,2);byte flags=Marshal.ReadByte(ace,1);
 Need(delta>=0&&delta<=size-8&&Marshal.ReadByte(ace,0)==0&&(flags&8)==0&&(!directory||(flags&3)==3)&&aceSize>=16&&aceSize<=size-delta,"ACE flags");
 IntPtr aceSid=IntPtr.Add(ace,8);Need(IsValidSid(aceSid)&&GetLengthSid(aceSid)<=aceSize-8&&EqualSid(aceSid,sid),"ACE SID");
 Console.WriteLine((directory?"directory":"child")+" NTFS owner and single ACE validated; flags="+flags+" protected="+((control&0x1000)!=0)+" mask="+Marshal.ReadInt32(ace,4).ToString("X"));
 }finally{if(sd!=IntPtr.Zero)Need(LocalFree(sd)==IntPtr.Zero,"free SD");}
 return id;}
static void Remove(string path,IntPtr sid,Id old,bool directory){
 IntPtr h=CreateFileW(path,0x10000|0x20000|0x80,0,IntPtr.Zero,3,0x200000|(directory?0x02000000u:0u),IntPtr.Zero);
 try{Id now=Check(h,path,sid,directory);Need(Same(old,now),"cleanup identity");byte del=1;Need(SetFileInformationByHandle(h,4,ref del,1),"handle deletion");}
 finally{Close(ref h);}
}
public static void Run(){
 string root=Path.GetFullPath(Path.GetTempPath()).TrimEnd(Path.DirectorySeparatorChar);
 string path=@"\\?\"+root+@"\WangMsiAclFixture-"+Guid.NewGuid().ToString("N");string file=path+@"\payload.bin";
 string sidText=WindowsIdentity.GetCurrent().User.Value;IntPtr sd=IntPtr.Zero,sid=IntPtr.Zero,dir=IntPtr.Zero,child=IntPtr.Zero;
 bool knownDir=false,knownFile=false;Id dirId=new Id(),fileId=new Id();
 try{Need(ConvertStringSidToSidW(sidText,out sid),"token SID");
 Need(ConvertStringSecurityDescriptorToSecurityDescriptorW("O:"+sidText+"D:P(A;OICI;FA;;;"+sidText+")",1,out sd,IntPtr.Zero),"SDDL");
 SA sa=new SA{Length=(uint)Marshal.SizeOf(typeof(SA)),Descriptor=sd,Inherit=0};Need(sa.Length==24,"SA size");Need(CreateDirectoryW(path,ref sa),"exclusive directory create");
 dir=CreateFileW(path,0x20000|0x80|0x20,1,IntPtr.Zero,3,0x02200000,IntPtr.Zero);
 dirId=Check(dir,path,sid,true);knownDir=true;
 child=CreateFileW(file,0x40000000|0x20000|0x80,1,IntPtr.Zero,1,0x200000,IntPtr.Zero);
 fileId=Check(child,file,sid,false);knownFile=true;
 Close(ref child);Remove(file,sid,fileId,false);knownFile=false;
 Close(ref dir);Remove(path,sid,dirId,true);knownDir=false;
 Need(!Directory.Exists(path)&&!File.Exists(file),"absence after handle delete");
 Console.WriteLine("PHYSICAL WINDOWS NTFS CUSTODY PRIMITIVES PASS; directory and inherited child exact ACL; verified handle-only cleanup; no install");
 }finally{Close(ref child);Close(ref dir);if(sd!=IntPtr.Zero)LocalFree(sd);if(sid!=IntPtr.Zero)LocalFree(sid);if(knownDir||knownFile)Console.WriteLine("Custody uncertain: no path deletion attempted.");}
}
}
'@
Add-Type -TypeDefinition $src
[WangMsiAclFixture]::Run()
