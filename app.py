import tkinter as tk
from tkinter import messagebox
import subprocess, ctypes, os, json, datetime, winreg, sys
from PIL import Image, ImageTk

APP='JEFLUVMENOT'
BG='#070b12'; PANEL='#101a28'; CYAN='#19c8ff'; TEXT='#eaf6ff'; MUTED='#8aa3b8'

def is_admin():
    try: return ctypes.windll.shell32.IsUserAnAdmin()
    except: return False

def run_ps(script):
    return subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-Command',script],capture_output=True,text=True,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))

def backup_registry():
    folder=os.path.join(os.environ.get('USERPROFILE',os.getcwd()),'JEFLUVMENOT_Backup')
    os.makedirs(folder,exist_ok=True)
    keys=[r'HKCU\Software\Microsoft\Windows\CurrentVersion\GameDVR',r'HKCU\Control Panel\Mouse',r'HKCU\Control Panel\Keyboard',r'HKLM\SYSTEM\CurrentControlSet\Services\Tcpip\Parameters']
    for i,k in enumerate(keys):
        subprocess.run(['reg','export',k,os.path.join(folder,f'backup_{i}.reg'),'/y'],capture_output=True)
    return folder

def apply_mouse():
    # Disable Enhance Pointer Precision; retain the user's pointer speed.
    k=winreg.OpenKey(winreg.HKEY_CURRENT_USER,r'Control Panel\Mouse',0,winreg.KEY_SET_VALUE)
    winreg.SetValueEx(k,'MouseSpeed',0,winreg.REG_SZ,'0')
    winreg.SetValueEx(k,'MouseThreshold1',0,winreg.REG_SZ,'0')
    winreg.SetValueEx(k,'MouseThreshold2',0,winreg.REG_SZ,'0')
    winreg.CloseKey(k)

def apply_keyboard():
    # Intentionally no forced repeat-rate changes; preserve the user's settings.
    return

def apply_windows():
    run_ps("New-Item -Path 'HKCU:\\Software\\Microsoft\\GameBar' -Force | Out-Null; Set-ItemProperty -Path 'HKCU:\\Software\\Microsoft\\GameBar' -Name AutoGameModeEnabled -Type DWord -Value 1")
    run_ps("New-Item -Path 'HKCU:\\System\\GameConfigStore' -Force | Out-Null; Set-ItemProperty -Path 'HKCU:\\System\\GameConfigStore' -Name GameDVR_Enabled -Type DWord -Value 0")

def apply_network():
    # Only set values if the installed adapter driver exposes the exact property/value.
    script = r'''
$adapters = Get-NetAdapter -Physical | Where-Object Status -eq 'Up'
foreach($a in $adapters){
  $props = Get-NetAdapterAdvancedProperty -Name $a.Name -ErrorAction SilentlyContinue
  $jumbo = $props | Where-Object {$_.DisplayName -match 'Jumbo'}
  if($jumbo){
    $v = $jumbo.ValidDisplayValues | Where-Object {$_ -match '9014|9KB|9014 Bytes'} | Select-Object -First 1
    if($v){ Set-NetAdapterAdvancedProperty -Name $a.Name -DisplayName $jumbo.DisplayName -DisplayValue $v -NoRestart -ErrorAction SilentlyContinue }
  }
  foreach($label in @('Transmit Buffers','Receive Buffers')){
    $p = $props | Where-Object {$_.DisplayName -eq $label}
    if($p -and ($p.ValidDisplayValues -contains '32')){ Set-NetAdapterAdvancedProperty -Name $a.Name -DisplayName $label -DisplayValue '32' -NoRestart -ErrorAction SilentlyContinue }
  }
}
'''
    run_ps(script)
    run_ps('Clear-DnsClientCache')

def start_optimizations():
    folder=backup_registry()
    apply_windows(); apply_mouse(); apply_keyboard(); apply_network()
    messagebox.showinfo(APP, f'การปรับแต่งเสร็จแล้ว\nสำรองค่าบางส่วนไว้ที่:\n{folder}\n\nหมายเหตุ: ค่า Jumbo Frame/Buffer จะเปลี่ยนเฉพาะเมื่อไดรเวอร์รองรับ และอาจต้องรีสตาร์ตเครื่องหรืออะแดปเตอร์')

root=tk.Tk(); root.title(APP); root.geometry('1100x760'); root.minsize(820,620); root.configure(bg=BG)
root.option_add('*Font',('Segoe UI',10))
# User wallpaper displayed as a banner and bundled into the EXE.
_base = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
_wall = os.path.join(_base, 'background.png')
try:
    _img = Image.open(_wall).convert('RGB')
    _img.thumbnail((1500, 260), Image.Resampling.LANCZOS)
    _photo = ImageTk.PhotoImage(_img)
    banner = tk.Label(root, image=_photo, bg=BG, bd=0)
    banner.image = _photo
    banner.pack(fill='x', padx=20, pady=(14, 4))
except Exception:
    header=tk.Frame(root,bg=BG); header.pack(fill='x',padx=32,pady=(26,12))
    tk.Label(header,text='JEFLUVMENOT',font=('Segoe UI',25,'bold'),fg=CYAN,bg=BG).pack(anchor='w')
    tk.Label(header,text='WINDOWS • NETWORK • MOUSE • KEYBOARD • FIVEM',font=('Segoe UI',9),fg=MUTED,bg=BG).pack(anchor='w',pady=(3,0))
body=tk.Frame(root,bg=PANEL,highlightbackground='#1b3449',highlightthickness=1); body.pack(fill='both',expand=True,padx=32,pady=14)
tk.Label(body,text='OPTIMIZATION CONTROL',font=('Segoe UI',16,'bold'),fg=TEXT,bg=PANEL).pack(anchor='w',padx=28,pady=(26,8))
tk.Label(body,text='กด START เพื่อใช้การตั้งค่าที่เลือกไว้',fg=MUTED,bg=PANEL).pack(anchor='w',padx=28)
items=[('Windows','เปิด Game Mode และปิด Game DVR'),('Network','ล้าง DNS และตั้งค่า LAN เฉพาะค่าที่ไดรเวอร์รองรับ'),('Mouse','ปิด Enhance Pointer Precision โดยคงความเร็วเมาส์เดิม'),('Keyboard','คงค่าคีย์บอร์ดเดิม ไม่บังคับเปลี่ยน'),('FiveM','ไม่ลบแคชเกมและไม่แก้ไฟล์เกม'),('RAM','ไม่ปรับแต่ง RAM ตามที่กำหนด')]
for title,desc in items:
    row=tk.Frame(body,bg='#0b1420'); row.pack(fill='x',padx=28,pady=5)
    tk.Label(row,text='●',fg=CYAN,bg='#0b1420',font=('Segoe UI',12)).pack(side='left',padx=(12,10),pady=10)
    col=tk.Frame(row,bg='#0b1420'); col.pack(side='left',fill='x',expand=True,pady=8)
    tk.Label(col,text=title,fg=TEXT,bg='#0b1420',font=('Segoe UI',10,'bold')).pack(anchor='w')
    tk.Label(col,text=desc,fg=MUTED,bg='#0b1420',font=('Segoe UI',9)).pack(anchor='w')

def start():
    if not is_admin():
        messagebox.showerror(APP,'กรุณาปิดโปรแกรมแล้วเปิดผ่าน RUN_AS_ADMIN.bat'); return
    if messagebox.askyesno(APP,'โปรแกรมจะสำรอง Registry บางส่วนและใช้การตั้งค่าที่ระบุ\nต้องการดำเนินการหรือไม่?'):
        try: start_optimizations()
        except Exception as e: messagebox.showerror(APP,f'เกิดข้อผิดพลาด: {e}')
btn=tk.Button(body,text='START',command=start,bg=CYAN,fg='#03101a',activebackground='#75ddff',activeforeground='#03101a',font=('Segoe UI',15,'bold'),relief='flat',cursor='hand2',width=20,pady=12); btn.pack(pady=(24,10))
tk.Label(body,text='JEFLUVMENOT  |  Local Windows utility',fg=MUTED,bg=PANEL,font=('Segoe UI',8)).pack(pady=(4,18))
footer=tk.Label(root,text='หมายเหตุ: ไม่รับประกัน FPS/Ping เพิ่มขึ้น ผลขึ้นกับเครื่อง ไดรเวอร์ และเครือข่าย',fg=MUTED,bg=BG,font=('Segoe UI',8)); footer.pack(pady=(0,14))
root.mainloop()
