# Uses the style/helpers of posters2.py (everything before "P={}") and renders three new posters.
import sys; sys.path.insert(0,'.')
exec(open('posters2.py',encoding='utf-8').read().split('\nP={}')[0])
P={}

# q01 night booking: moon + stars, new booking chip
stars=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity="{o}"/>' for x,y,r,o in [(170,120,5,.7),(300,60,4,.5),(880,90,6,.8),(960,250,4,.5),(120,420,4,.45),(820,470,5,.6),(990,560,4,.4),(240,620,5,.5)])
P['q01']=poster('D','Siz yatırsınız. <b>Qəbul isə yazılır.</b>','Müştəri gecə də linkinizdən boş saatı özü seçir.','<div style="position:absolute;left:0;right:0;top:-70px;height:720px">'+svg(f'''{stars}
 <circle cx="540" cy="330" r="250" fill="#fff" opacity=".06"/>
 <g filter="url(#sh)"><path d="M610 120a215 215 0 1 0 150 330a175 175 0 1 1-150-330z" fill="url(#gG)"/>
 <path d="M610 120a215 215 0 0 0-210 120a200 200 0 0 1 150-90z" fill="#fff" opacity=".35"/></g>
 <circle cx="460" cy="420" r="22" fill="#E08900" opacity=".35"/><circle cx="530" cy="500" r="14" fill="#E08900" opacity=".3"/>
 <text x="760" y="200" font-family="Inter Display" font-weight="800" font-size="64" fill="#fff" opacity=".55">z</text>
 <text x="820" y="140" font-family="Inter Display" font-weight="800" font-size="46" fill="#fff" opacity=".4">z</text>''')
 +chip('left:60px;top:110px;transform:rotate(-6deg)','23:14','Saat',(ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>'),BLU))
 +chip('right:60px;top:440px;transform:rotate(4deg)','Yeni qəbul yazıldı','Sabah, 10:00 · Nigar',(ic(CK,34,3),GRN))
 +chip('left:90px;top:560px;transform:rotate(-3deg)','Linkdən özü yazıldı','',(ic('<path d="M10 14a4 4 0 0 0 5.700 0l3-3a4 4 0 0 0-5.700-5.700l-1 1"/><path d="M14 10a4 4 0 0 0-5.700 0l-3 3a4 4 0 0 0 5.700 5.700l1-1"/>'),BLU))+'</div>',
 '','')

# q02 reschedule: slot moves from 14:30 to 16:00
def slot(x,y,t,label,active):
    f='url(#gB)' if active else '#fff'; tc='#fff' if active else '#8A98AE'; dec='' if active else f'<line x1="{x+40}" y1="{y+95}" x2="{x+300}" y2="{y+95}" stroke="#E5484D" stroke-width="8" stroke-linecap="round"/>'
    return f'''<g filter="url(#sh)"><rect x="{x}" y="{y}" width="340" height="190" rx="44" fill="{f}"/></g>
 <text x="{x+170}" y="{y+118}" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="92" fill="{tc}">{t}</text>
 <text x="{x+170}" y="{y+164}" text-anchor="middle" font-family="Inter" font-weight="600" font-size="26" fill="{tc}" opacity=".85">{label}</text>{dec}'''
P['q02']=poster('L','Vaxtı dəyişmək lazımdır? <b>Zəng gözləməyin.</b>','Müştəri xatırlatmadan vaxtı bir toxunuşla dəyişir.',svg(f'''
 {slot(90,110,'14:30','Köhnə vaxt',False)}
 <path d="M450 205 C 520 110, 580 110, 640 190" fill="none" stroke="#1747D8" stroke-width="12" stroke-linecap="round" stroke-dasharray="4 22"/>
 <path d="M612 172 l34 26 l-40 14" fill="none" stroke="#1747D8" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
 {slot(650,110,'16:00','Yeni vaxt',True)}''')
 +f'<div class="c" style="left:110px;top:370px;transform:rotate(-3deg);border-radius:36px 36px 36px 10px;padding:28px 32px;white-space:normal;width:560px;display:block"><div class="cs" style="color:#1747D8;font-weight:700;margin-bottom:8px">Xatırlatma · WhatsApp</div><div style="font-size:30px;line-height:42px;font-weight:500">Sabah saat <b>14:30</b>-da qəbulunuz var.</div><div style="display:flex;gap:14px;margin-top:18px"><span class="pill" style="font-size:25px;padding:12px 24px;background:#F1F4FA;color:#3B4A60">Gələcəm</span><span class="pill b" style="font-size:25px;padding:12px 24px">Vaxtı dəyiş</span></div></div>'
 +chip('right:60px;top:450px;transform:rotate(4deg)','Təqvim yeniləndi','',(ic(CK,34,3),GRN)),
 '','')

# q03 bulk message: one paper plane splitting into many
trails=''.join(f'<path d="M520 380 C 650 {380+dy*.3}, 760 {380+dy*.8}, 900 {380+dy}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="5" stroke-dasharray="3 16" stroke-linecap="round"/>' for dy in (-250,-130,0,130,250))
P['q03']=poster('D','Qrafik dəyişdi? <b>Hamıya bir mesajla.</b>','Toplu WhatsApp mesajı ilə bütün müştərilərinizə xəbər verin.',svg(f'''{trails}
 <g transform="rotate(-12 340 380)" filter="url(#sh)">
  <polygon points="120,380 560,220 430,560" fill="url(#gW)"/>
  <polygon points="300,420 560,220 340,520" fill="#B9CCF5"/>
  <polygon points="300,420 340,520 330,450" fill="#8DB0FF"/>
 </g>''')
 +''.join(f'<div class="av" style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;font-size:{int(s*.36)}px;border:5px solid #fff;box-shadow:0 16px 36px rgba(4,16,64,.4)">{t}</div>' for x,y,s,t in [(860,70,96,'AM'),(900,200,88,'NH'),(870,330,104,'LQ'),(900,465,88,'SR'),(860,580,96,'GƏ')])
 +chip('left:60px;top:40px;transform:rotate(-5deg)','Bayram günləri iş qrafikimiz','Toplu mesaj','')
 +chip('left:90px;top:590px;transform:rotate(3deg)','Göndərildi','Bütün müştərilərə',(ic(CK,34,3),GRN)),
 '','')

import os
os.makedirs('out3',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in P.items():
        pg.set_content(v); pg.wait_for_timeout(300); pg.screenshot(path=f'out3/{k}.png')
    b.close()
from PIL import Image
for k in P:
    Image.open(f'out3/{k}.png').convert('RGB').save(f'../posts/{k}.jpg',quality=93)
