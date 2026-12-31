# Uses the style/helpers of posters2.py (everything before "P={}") and renders three new posters (t01-t03).
import sys, os, math; sys.path.insert(0,'.')
exec(open('posters2.py',encoding='utf-8').read().split('\nP={}')[0])
P={}
OUT=os.environ.get('OUT','out5')
LOCK='<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'
GREY='background:#EEF1F6;color:#5B6B82'

# t01 free slots only: tear-off calendar page + slot chips
cells=''
for r in range(4):
    for c in range(5):
        x=170+c*68; y=300+r*62; busy=(r*5+c) in (1,2,6,8,11,13,17)
        cells+=f'<rect x="{x}" y="{y}" width="52" height="46" rx="12" fill="{"url(#gB)" if busy else "#E6EEFF"}"/>'
P['t01']=poster('L','Bir saata iki müştəri? <b>Belə qarışıqlıq olmur.</b>','Linkinizdə müştəri yalnız boş saatları görür.',svg(f'''
 <ellipse cx="330" cy="620" rx="250" ry="34" fill="#0B2A8F" opacity=".22" filter="url(#bl)"/>
 <g transform="rotate(-7 330 360)" filter="url(#sh)">
  <rect x="130" y="130" width="400" height="460" rx="44" fill="url(#gW)"/>
  <rect x="130" y="130" width="400" height="140" rx="44" fill="url(#gB)"/><rect x="130" y="220" width="400" height="50" fill="url(#gB)"/>
  <text x="330" y="232" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="72" fill="#fff">Cümə</text>
  {''.join(f'<rect x="{x}" y="100" width="26" height="70" rx="13" fill="#0B1B33"/>' for x in (220,414))}
  {cells}
 </g>
 <path d="M575 140 V590" fill="none" stroke="#1747D8" stroke-width="8" stroke-linecap="round" stroke-dasharray="3 20"/>''')
 +chip('left:600px;top:90px;transform:rotate(2deg)','10:00 · Dolu','Nigar',(ic(LOCK),GREY))
 +chip('left:620px;top:270px;transform:rotate(-2deg)','11:30 · Dolu','Leyla',(ic(LOCK),GREY))
 +chip('left:600px;top:450px;transform:rotate(2deg)','14:30 · Boş','Seçmək olar',(ic(CK,34,3),GRN),'blue'),
 '','')

# t02 cancelled slot -> bulk message: paper plane with trail to avatars
P['t02']=poster('D','Qəbul ləğv oldu? <b>Saat boş qalmasın.</b>','Bir mesajla bütün müştərilərinizə xəbər verin.',svg(f'''
 <path d="M150 600 C 300 560, 300 420, 430 380" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="7" stroke-linecap="round" stroke-dasharray="2 22"/>
 <g transform="rotate(-18 560 300)" filter="url(#sh)">
  <polygon points="380,330 760,170 600,430" fill="url(#gW)"/>
  <polygon points="600,430 760,170 560,370" fill="#C4D8FF"/>
  <polygon points="560,370 600,430 590,480" fill="#8DB0FF"/>
  <polygon points="380,330 760,170 560,370" fill="#fff" opacity=".6"/>
 </g>''')
 +f'<div class="c" style="left:60px;top:40px;transform:rotate(-4deg);border-radius:36px 36px 36px 10px;padding:28px 32px;white-space:normal;width:440px;display:block"><div class="cs" style="color:#1747D8;font-weight:700;margin-bottom:8px">Toplu mesaj · WhatsApp</div><div style="font-size:31px;line-height:42px;font-weight:500">Bu gün saat <b>16:00</b> boşaldı. Yazılmaq istəyirsiniz?</div></div>'
 +''.join(f'<div class="av" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;font-size:{int(s*.36)}px;border:5px solid #fff;box-shadow:0 16px 36px rgba(4,16,64,.4)">{t}</div>' for x,y,s,t in [(800,330,108,'AM'),(920,440,88,'NH'),(780,480,92,'LQ'),(900,580,78,'SR')])
 +chip('left:70px;top:590px;transform:rotate(-3deg)','Hamıya göndərildi','',(ic(CK,34,3),GRN)),
 '','')

# t03 important dates on the client card: gift box
P['t03']=poster('L','Müştərinizin ad günü? <b>Kartında yazılıb.</b>','Vacib günlər müştəri kartında saxlanılır.',svg(f'''
 <ellipse cx="560" cy="630" rx="270" ry="36" fill="#0B2A8F" opacity=".22" filter="url(#bl)"/>
 <g transform="rotate(-6 560 420)" filter="url(#sh)">
  <rect x="370" y="330" width="380" height="290" rx="30" fill="url(#gB)"/>
  <rect x="340" y="260" width="440" height="100" rx="28" fill="#6E9BFF"/>
  <rect x="340" y="260" width="440" height="40" rx="20" fill="#fff" opacity=".22"/>
  <rect x="530" y="260" width="60" height="360" fill="url(#gG)"/>
  <path d="M560 262 C 480 160, 390 210, 450 262 Z" fill="none" stroke="#FFC233" stroke-width="26" stroke-linejoin="round"/>
  <path d="M560 262 C 640 160, 730 210, 670 262 Z" fill="none" stroke="#FFC233" stroke-width="26" stroke-linejoin="round"/>
  <circle cx="560" cy="262" r="30" fill="url(#gG)"/>
 </g>
 {''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".85"/>' for x,y,r,c in [(250,190,14,'#FFC233'),(870,160,12,'#2A63F5'),(220,430,10,'#FF9A8B'),(900,420,16,'#FFC233'),(800,90,9,'#FF9A8B')])}''')
 +f'<div class="c" style="left:60px;top:80px;transform:rotate(-5deg)"><div class="av">LH</div><div><div class="ct">Leyla Həsənova</div><div class="cs">Müştəri kartı</div></div></div>'
 +chip('right:56px;top:250px;transform:rotate(5deg)','Ad günü','3 dekabr',(ic('<path d="M4 21h16M5 21v-8h14v8M12 13V8M12 4.500v.5"/>'),BLU))
 +chip('left:70px;top:560px;transform:rotate(3deg)','Toy ildönümü','Qeyd',(ic('<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.500 6.500l4 4"/>'),BLU)),
 '','')

os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in P.items():
        pg.set_content(v); pg.wait_for_timeout(300); pg.screenshot(path=f'{OUT}/{k}.png')
    b.close()
from PIL import Image
for k in P:
    Image.open(f'{OUT}/{k}.png').convert('RGB').save(f'../posts/{k}.jpg',quality=93)
