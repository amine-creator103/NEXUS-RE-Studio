# Copyright © 2026 Amine Elouali. All rights reserved.
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from . import __version__
from .analyzer import inspect, hex_preview, disassemble, save_report

class Studio(tk.Tk):
    def __init__(self):
        super().__init__(); self.title('NEXUS RE Studio | Free Alpha'); self.geometry('1120x740'); self.minsize(750,450)
        self.configure(bg='#111827'); self.report=None; self.data=None; self.target=None; self.pool=ThreadPoolExecutor(max_workers=1); self.busy=False
        style=ttk.Style(self); style.theme_use('clam'); style.configure('.',background='#182230',foreground='#e2e8f0',fieldbackground='#253449',bordercolor='#334155'); style.configure('TButton',padding=7); style.configure('TNotebook.Tab',padding=[12,8]); style.map('TNotebook.Tab',background=[('selected','#334f70')]); style.configure('Treeview',background='#101923',fieldbackground='#101923',foreground='#dbeafe',rowheight=25); style.configure('Treeview.Heading',background='#26374a',foreground='#dbeafe'); style.map('Treeview',background=[('selected','#315782')]); style.configure('Title.TLabel',font=('TkDefaultFont',18,'bold'))
        bar=ttk.Frame(self,padding=12); bar.pack(fill='x'); ttk.Label(bar,text='NEXUS / RE STUDIO',style='Title.TLabel').pack(side='left'); ttk.Label(bar,text='FREE · '+__version__).pack(side='right')
        controls=ttk.Frame(self,padding=(12,4)); controls.pack(fill='x'); self.open_btn=ttk.Button(controls,text='Open binary…',command=self.open); self.open_btn.pack(side='left'); self.dis_btn=ttk.Button(controls,text='Disassemble',command=self.run_dis,state='disabled'); self.dis_btn.pack(side='left',padx=6); self.export_btn=ttk.Button(controls,text='Export JSON',command=self.export,state='disabled'); self.export_btn.pack(side='left'); ttk.Button(controls,text='About / limits',command=self.about).pack(side='right');
        self.status=tk.StringVar(value='Ready • Static inspection only • No target execution'); ttk.Label(self,textvariable=self.status,padding=10).pack(side='bottom',fill='x')
        body=ttk.Panedwindow(self,orient='horizontal'); body.pack(fill='both',expand=True,padx=12,pady=8); sidebar=ttk.Frame(body,padding=8); body.add(sidebar,weight=1); ttk.Label(sidebar,text='FILE / SECTIONS').pack(anchor='w',pady=6); self.tree=ttk.Treeview(sidebar,columns=('address','size'),show='tree headings',selectmode='browse'); self.tree.heading('#0',text='Name'); self.tree.heading('address',text='Address'); self.tree.heading('size',text='Bytes'); self.tree.column('#0',width=150); self.tree.column('address',width=95); self.tree.column('size',width=80); self.tree.pack(fill='both',expand=True); self.tree.bind('<<TreeviewSelect>>',self.section_selected); self.offsets={}
        work=ttk.Frame(body); body.add(work,weight=4); self.tabs=ttk.Notebook(work); self.tabs.pack(fill='both',expand=True); self.views={}
        for name in ('Overview','Hex','Strings','Disassembly','Archive'):
            frame=ttk.Frame(self.tabs); self.tabs.add(frame,text=name); t=tk.Text(frame,wrap='none',bg='#0e1621',fg='#dce9f7',insertbackground='white',selectbackground='#315782',font=('TkFixedFont',10),padx=10,pady=10); sy=ttk.Scrollbar(frame,command=t.yview); sx=ttk.Scrollbar(frame,orient='horizontal',command=t.xview); t.configure(yscrollcommand=sy.set,xscrollcommand=sx.set); sy.pack(side='right',fill='y'); sx.pack(side='bottom',fill='x'); t.pack(fill='both',expand=True); t.configure(state='disabled'); self.views[name]=t
        self.setview('Overview','Open an authorized binary, installer or archive to begin.\n\nThis alpha performs read-only local inspection. No cloud connection is required.'); self.bind('<Control-o>',lambda e:self.open()); self.protocol('WM_DELETE_WINDOW',self.close)
    def setview(self,name,content):
        t=self.views[name]; t.configure(state='normal'); t.delete('1.0','end'); t.insert('1.0',content); t.configure(state='disabled')
    def task(self,fn,done):
        if self.busy:return
        self.busy=True; self.open_btn.configure(state='disabled'); self.dis_btn.configure(state='disabled'); self.export_btn.configure(state='disabled'); future=self.pool.submit(fn)
        def poll():
            if not future.done(): self.after(80,poll); return
            self.busy=False; self.open_btn.configure(state='normal')
            try: done(future.result())
            except Exception as e: self.status.set('Operation failed'); messagebox.showerror('NEXUS',str(e))
            if self.report: self.export_btn.configure(state='normal'); self.dis_btn.configure(state='normal' if self.report['format'] in ('ELF','PE') else 'disabled')
        self.after(80,poll)
    def open(self):
        if self.busy:return
        p=filedialog.askopenfilename(title='Select binary or installer')
        if p: self.status.set('Inspecting '+Path(p).name+'…'); self.task(lambda:inspect(p),lambda result:self.loaded(p,result))
    def loaded(self,p,result):
        self.target=p; self.report,self.data=result; r=self.report; self.offsets={}; self.tree.delete(*self.tree.get_children()); root=self.tree.insert('','end',text=r['name'],open=True); self.offsets[root]=0
        for s in r['sections']:
            i=self.tree.insert(root,'end',text=s['name'] or '(unnamed)',values=(hex(s['address']),s['size'])); self.offsets[i]=s['offset']
        self.setview('Overview','\n'.join(f'{k.upper():16} {v}' for k,v in r.items() if k not in ('sections','strings','members','warnings'))+'\n\nSections: '+str(len(r['sections']))+'\nStrings: '+str(len(r['strings']))+'\nArchive entries: '+str(len(r['members']))+'\n\n'+'\n'.join(r['warnings']))
        self.setview('Hex',hex_preview(self.data)); self.setview('Strings','\n'.join(f'{s["offset"]:08X}  {s["text"]}' for s in r['strings'])); self.setview('Archive','\n'.join(f'{m["size"]:12}  {m["name"]}' for m in r['members']) or 'No supported archive listing.'); self.setview('Disassembly','Select Disassemble to invoke the installed objdump tool.'); self.tabs.select(0); self.status.set(f'{r["format"]} • {r["architecture"]} • {r["size"]:,} bytes • Read-only')
    def section_selected(self,event):
        sel=self.tree.selection()
        if sel and self.data is not None: self.setview('Hex',hex_preview(self.data,self.offsets.get(sel[0],0))); self.tabs.select(1)
    def run_dis(self):
        if self.report:
            self.status.set('Running bounded static disassembly…'); data=self.data; fmt=self.report['format']; self.task(lambda:disassemble(data,fmt),self.dis_done)
    def dis_done(self,text): self.setview('Disassembly',text); self.tabs.select(3); self.status.set('Disassembly finished — inspect tool exit status')
    def export(self):
        if not self.report:return
        p=filedialog.asksaveasfilename(defaultextension='.json',filetypes=[('JSON report','*.json')],initialfile='nexus-report.json')
        if p:
            try:
                if Path(p).resolve()==Path(self.target).resolve() or (Path(p).exists() and Path(p).samefile(self.target)): raise ValueError('Cannot overwrite analyzed input.')
                save_report(self.report,p); self.status.set('Exported '+p)
            except (OSError,ValueError) as e: messagebox.showerror('Export failed',str(e))
    def about(self): messagebox.showinfo('NEXUS RE Studio','Free Alpha 0.1.0\nCopyright © 2026 Amine Elouali. All rights reserved.\nELF/PE metadata, ASCII strings, hex previews, ZIP listing, optional objdump.\nNo decompiler, debugger, AI/MCP, Pro entitlement or full-format support yet.\nUntrusted inputs should be inspected inside an isolated VM.')
    def close(self): self.pool.shutdown(wait=False,cancel_futures=True); self.destroy()

def main(): Studio().mainloop()
if __name__=='__main__': main()
