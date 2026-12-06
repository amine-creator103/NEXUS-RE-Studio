# Copyright © 2026 Amine Elouali. All rights reserved.
import unittest, tempfile, struct, zipfile, shutil, sys
from pathlib import Path
from nexus.analyzer import inspect, hex_preview, disassemble, save_report

class AnalyzerTests(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory(); self.dir=Path(self.tmp.name)
    def tearDown(self): self.tmp.cleanup()
    def fixture(self,name,data): p=self.dir/name; p.write_bytes(data); return p
    def test_elf(self):
        p=self.fixture('fixture.elf',b'\x7fELF'+bytes([2,1,1])+bytes(9)+struct.pack('<HHIQQQIHHHHHH',2,62,1,0x401000,0,0,0,64,0,0,64,0,0))
        r,_=inspect(p); self.assertEqual((r['format'],r['architecture'],r['entry']),('ELF','x86-64',0x401000))
    def test_pe(self):
        b=bytearray(512); b[:2]=b'MZ'; struct.pack_into('<I',b,60,128); b[128:132]=b'PE\0\0'; struct.pack_into('<HHIIIHH',b,132,0x8664,1,0,0,0,112,2); struct.pack_into('<H',b,152,0x20b); struct.pack_into('<I',b,168,0x1000); b[264:269]=b'.text'; struct.pack_into('<IIII',b,272,16,0x1000,16,400)
        r,_=inspect(self.fixture('fixture.exe',b)); self.assertEqual(r['format'],'PE'); self.assertEqual(r['entry'],0x1000); self.assertEqual(r['sections'][0]['name'],'.text')
    def test_run_read_only(self):
        p=self.fixture('installer.run',b'#!/bin/sh\necho hello world\n'); before=p.read_bytes(); r,d=inspect(p); self.assertIn('installer',r['format']); self.assertEqual(p.read_bytes(),before); self.assertIn('echo hello world', [s['text'] for s in r['strings']]); self.assertIn('00000010',hex_preview(d))
    def test_zip_listing_no_extract(self):
        p=self.dir/'app.apk'
        with zipfile.ZipFile(p,'w') as z: z.writestr('AndroidManifest.xml','fixture'); z.writestr('../outside.txt','test')
        r,_=inspect(p); self.assertEqual(r['format'],'Android APK / ZIP'); self.assertEqual(len(r['members']),2); self.assertFalse((self.dir.parent/'outside.txt').exists())
    def test_malformed(self):
        r,_=inspect(self.fixture('bad',b'\x7fELF')); self.assertTrue(r['warnings'])
    def test_json(self):
        p=self.fixture('sample',b'hello world'); r,_=inspect(p); out=self.dir/'report.json'; save_report(r,out); self.assertIn(r['sha256'],out.read_text())
    @unittest.skipUnless(Path('/bin/true').exists() and shutil.which('objdump'),'Linux fixture and objdump required')
    def test_real_elf_disassembly(self):
        r,d=inspect('/bin/true'); self.assertEqual(r['format'],'ELF'); self.assertTrue(r['sections']); out=disassemble(d,r['format']); self.assertIn('Disassembly of section',out); self.assertIn('Tool exit status: 0',out)
if __name__=='__main__': unittest.main()
