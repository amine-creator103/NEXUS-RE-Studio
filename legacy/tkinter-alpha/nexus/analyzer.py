# Copyright © 2026 Amine Elouali. All rights reserved.
"""Bounded, read-only inspection of local files. No target execution."""
import hashlib, json, os, re, shutil, struct, subprocess, tempfile, zipfile
from pathlib import Path

MAX_FILE = 64 * 1024 * 1024
MAX_STRINGS = 3000
MAX_SECTIONS = 4096
ARCH_ELF = {3:'x86', 62:'x86-64', 40:'ARM', 183:'AArch64', 243:'RISC-V', 8:'MIPS', 20:'PowerPC', 21:'PowerPC64'}
ARCH_PE = {0x14c:'x86', 0x8664:'x86-64', 0xaa64:'AArch64', 0x1c4:'ARM'}

def inspect(path):
    p = Path(path)
    if not p.is_file(): raise ValueError('Select a regular file.')
    with p.open('rb') as f: data = f.read(MAX_FILE+1)
    if len(data)>MAX_FILE: raise ValueError('Alpha inspection limit: 64 MiB.')
    r = dict(name=p.name, size=len(data), sha256=hashlib.sha256(data).hexdigest(), format='Unknown', architecture='Unknown', entry=None, sections=[], strings=[], members=[], warnings=[])
    def unpack(fmt, offset): return struct.unpack_from(fmt,data,offset)
    try:
        if data.startswith(b'\x7fELF'):
            r['format']='ELF'
            if len(data)<16 or data[4] not in (1,2) or data[5] not in (1,2): raise ValueError('Invalid ELF identification')
            wide=data[4]==2; e='<' if data[5]==1 else '>'
            h=unpack(e+('HHIQQQIHHHHHH' if wide else 'HHIIIIIHHHHHH'),16)
            r.update(architecture=ARCH_ELF.get(h[1],f'ELF machine {h[1]}'),bits=64 if wide else 32,entry=h[3],byte_order='little' if e=='<' else 'big')
            shoff,shsize,shnum,shstr=h[5],h[10],h[11],h[12]
            sf=e+('IIQQQQIIQQ' if wide else 'IIIIIIIIII'); minimum=struct.calcsize(sf)
            if shnum and shsize>=minimum and shnum<=MAX_SECTIONS and shoff+shsize*shnum<=len(data):
                rows=[unpack(sf,shoff+i*shsize) for i in range(shnum)]
                names=b''
                if shstr<len(rows):
                    s=rows[shstr]; names=data[s[4]:s[4]+s[5]]
                for i,s in enumerate(rows):
                    n=names[s[0]:].split(b'\0',1)[0].decode('utf-8','replace') if s[0]<len(names) else str(i)
                    r['sections'].append(dict(name=n,address=s[3],offset=s[4],size=s[5]))
            elif shnum: r['warnings'].append('Section table unavailable or exceeds limits.')
        elif data.startswith(b'MZ'):
            r['format']='DOS MZ / possible PE'
            off=unpack('<I',60)[0]
            if data[off:off+4]==b'PE\0\0':
                r['format']='PE'; machine,count,_,_,_,opt,_=unpack('<HHIIIHH',off+4)
                r['architecture']=ARCH_PE.get(machine,f'PE machine {machine}')
                magic=unpack('<H',off+24)[0] if opt>=2 else 0
                if magic in (0x10b,0x20b) and opt>=32:
                    r['bits']=32 if magic==0x10b else 64
                    r['entry']=unpack('<I',off+40)[0]; r['entry_kind']='RVA'
                base=off+24+opt
                if count>MAX_SECTIONS or base+count*40>len(data): raise ValueError('Invalid PE section table')
                for i in range(count):
                    pos=base+i*40; name=data[pos:pos+8].rstrip(b'\0').decode('ascii','replace'); vs,va,rs,ro=unpack('<IIII',pos+8)
                    r['sections'].append(dict(name=name,address=va,offset=ro,size=rs,virtual_size=vs))
        elif data.startswith(b'#!'):
            r['format']='Script / possible self-extracting installer' if p.suffix.lower()=='.run' else 'Script'; r['interpreter']=data[:512].split(b'\n',1)[0].decode('utf-8','replace'); r['warnings'].append('Installer is not executed or extracted.')
        elif data[:4] in (b'\xfe\xed\xfa\xce',b'\xce\xfa\xed\xfe',b'\xfe\xed\xfa\xcf',b'\xcf\xfa\xed\xfe',b'\xca\xfe\xba\xbe',b'\xbe\xba\xfe\xca'):
            r['format']='Mach-O or universal / Java class (magic only)' if data[:4]==b'\xca\xfe\xba\xbe' else 'Mach-O (magic only)'
        elif data.startswith(b'dex\n'): r['format']='Android DEX (magic only)'
        elif data.startswith(b'\0asm'): r['format']='WebAssembly (magic only)'
        elif data.startswith(b'!<arch>\n'): r['format']='ar archive (magic only)'
        elif data.startswith(b'\x1f\x8b'): r['format']='Gzip (magic only)'
        elif data.startswith(b'7z\xbc\xaf\x27\x1c'): r['format']='7-Zip (magic only)'
        elif data.startswith(b'\xfd7zXZ\x00'): r['format']='XZ (magic only)'
        if data.startswith(b'PK\x03\x04') or data.startswith(b'PK\x05\x06'):
            r['format']='ZIP container'
            import io
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for item in z.infolist()[:MAX_SECTIONS]: r['members'].append(dict(name=item.filename,size=item.file_size))
                if len(z.infolist())>MAX_SECTIONS: r['warnings'].append('Archive listing truncated.')
                names={i.filename for i in z.infolist()}
                if 'AndroidManifest.xml' in names: r['format']='Android APK / ZIP'
                elif 'META-INF/MANIFEST.MF' in names: r['format']='Java JAR / ZIP'
    except (ValueError,struct.error,zipfile.BadZipFile,OverflowError) as exc:
        r['warnings'].append(f'Partial or malformed structure: {exc}')
    for m in re.finditer(rb'[\x20-\x7e]{5,}',data):
        r['strings'].append(dict(offset=m.start(),text=m.group()[:512].decode('ascii')))
        if len(r['strings'])>=MAX_STRINGS: r['warnings'].append('ASCII string results capped at 3000.'); break
    return r,data

def hex_preview(data, start=0, length=8192):
    start=max(0,min(start,len(data))); end=min(len(data),start+min(length,65536)); lines=[]
    for off in range(start,end,16):
        b=data[off:min(end,off+16)]; lines.append(f'{off:08X}  {b.hex(" "):<47}  '+''.join(chr(c) if 32<=c<127 else '.' for c in b))
    return '\n'.join(lines)

def disassemble(data, fmt, tool=None):
    if fmt not in ('ELF','PE'): return 'Disassembly available for ELF/PE only in this alpha.'
    tool=tool or shutil.which('objdump') or shutil.which('llvm-objdump')
    if not tool: return 'Install GNU binutils (objdump) or LLVM objdump and add it to PATH.'
    # Read a snapshot, not the original; no shell, no target execution. Bound output on disk.
    with tempfile.TemporaryDirectory(prefix='nexus-') as d:
        p=Path(d)/'target.bin'; p.write_bytes(data)
        out=Path(d)/'output.txt'
        with out.open('wb') as f:
            proc=subprocess.Popen([tool,'-d',str(p)],stdout=f,stderr=subprocess.STDOUT,cwd=d)
            import time
            deadline=time.monotonic()+15
            limited=False
            try:
                while proc.poll() is None:
                    if time.monotonic()>deadline or out.stat().st_size>2*1024*1024:
                        limited=True; proc.kill(); break
                    time.sleep(.05)
            finally: proc.wait()
        with out.open('rb') as f: text=f.read(2*1024*1024).decode('utf-8','replace')
        return text+ ('\n[Stopped: time/output limit]' if limited else f'\n[Tool exit status: {proc.returncode}]')

def save_report(report, path):
    Path(path).write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding='utf-8')
