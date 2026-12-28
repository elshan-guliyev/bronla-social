# Uses the style/helpers of posters2.py (everything before "P={}") and renders three new posters (r01-r03).
import sys, os, math; sys.path.insert(0,'.')
exec(open('posters2.py',encoding='utf-8').read().split('\nP={}')[0])
P={}
OUT=os.environ.get('OUT','out4')

# r01 client card: stacked index cards + visit history timeline
P['r01']=poster('L','Keçən dəfə nə etmişdiniz? <b>Kart xatırlayır.</b>','Tarixçə və qeydlər hər müştərinin kartında.',svg(f'''
 <ellipse cx="330" cy="600" rx="260" ry="36" fill="#0B2A8F" opacity=".22" filter="url(#bl)"/>
 <g transform="rotate(-13 320 340)" filter="url(#shs)"><rect x="130" y="130" width="380" height="440" rx="40" fill="#8DB0FF"/></g>
 <g transform="rotate(-6 320 340)" filter="url(#shs)"><rect x="130" y="130" width="380" height="440" rx="40" fill="#C4D8FF"/></g>
 <g transform="rotate(3 320 340)" filter="url(#sh)"><rect x="130" y="130" width="380" height="440" rx="40" fill="url(#gW)"/>
  <rect x="130" y="130" width="380" height="120" rx="40" fill="url(#gB)"/><rect x="130" y="200" width="380" height="50" fill="url(#gB)"/>
  <circle cx="320" cy="250" r="66" fill="#fff"/><circle cx="320" cy="250" r="56" fill="#DDE8FF"/>
  <text x="320" y="266" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="44" fill="#1747D8">NH</text>
  <rect x="210" y="350" width="220" height="24" rx="12" fill="#0B1B33"/>
  <rect x="180" y="408" width="280" height="16" rx="8" fill="#B9C7E6"/><rect x="180" y="444" width="230" height="16" rx="8" fill="#B9C7E6"/><rect x="180" y="480" width="260" height="16" rx="8" fill="#B9C7E6"/>
 </g>
 <path d="M560 120 V600" fill="none" stroke="#1747D8" stroke-width="8" stroke-linecap="round" stroke-dasharray="3 20"/>
 {''.join(f'<g filter="url(#shs)"><circle cx="560" cy="{y}" r="22" fill="#fff"/><circle cx="560" cy="{y}" r="12" fill="#1747D8"/></g>' for y in (150,350,550))}''')
 +chip('left:610px;top:96px;transform:rotate(2deg)','Saç boyası','12 oktyabr')
 +chip('left:610px;top:296px;transform:rotate(-2deg)','Saç kəsimi','9 noyabr')
 +chip('left:610px;top:482px;transform:rotate(2deg)','Qısa kəsimi sevir','Qeyd',(ic('<path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.500 6.500l4 4"/>'),BLU)),
 '','')

# r02 reviews: big speech bubble with a heart, small bubbles around
P['r02']=poster('D','Razı müştəri danışır. <b>Yeni müştəri eşidir.</b>','Qəbuldan sonra rəy sorğusu müştəriyə özü gedir.',svg(f'''
 <circle cx="520" cy="330" r="270" fill="#fff" opacity=".06"/>
 <g transform="rotate(-5 520 330)" filter="url(#sh)">
  <path d="M290 110h460a70 70 0 0 1 70 70v250a70 70 0 0 1-70 70H520l-130 110v-110h-100a70 70 0 0 1-70-70V180a70 70 0 0 1 70-70z" fill="url(#gW)"/>
  <path d="M290 110h460a70 70 0 0 1 70 70v40H220v-40a70 70 0 0 1 70-70z" fill="#fff" opacity=".7"/>
  <path d="M520 420c-90-62-130-104-130-156a66 66 0 0 1 130-22a66 66 0 0 1 130 22c0 52-40 94-130 156z" fill="url(#gR)"/>
  <ellipse cx="462" cy="244" rx="30" ry="16" fill="#fff" opacity=".35" transform="rotate(-30 462 244)"/>
 </g>
 <g filter="url(#shs)" opacity=".9"><path d="M850 70h120a30 30 0 0 1 30 30v70a30 30 0 0 1-30 30h-50l-40 34v-34h-30a30 30 0 0 1-30-30v-70a30 30 0 0 1 30-30z" fill="url(#gBL)"/></g>
 <g fill="#fff"><circle cx="880" cy="135" r="9"/><circle cx="910" cy="135" r="9"/><circle cx="940" cy="135" r="9"/></g>
 <g filter="url(#shs)" opacity=".85"><path d="M90 250h100a26 26 0 0 1 26 26v56a26 26 0 0 1-26 26h-20v30l-36-30H90a26 26 0 0 1-26-26v-56a26 26 0 0 1 26-26z" fill="url(#gBL)"/></g>''')
 +chip('right:50px;top:470px;transform:rotate(4deg)','Rəy sorğusu göndərildi','Qəbuldan sonra',(ic(CK,34,3),GRN))
 +chip('left:70px;top:590px;transform:rotate(-3deg)','Yeni rəy səhifənizdə','',(ic('<path d="M12 3l2.700 5.600 6.100.900-4.400 4.300 1 6.100L12 17l-5.400 2.900 1-6.100-4.400-4.300 6.100-.900z"/>'),BLU)),
 '','')

# r03 report: donut chart
def seg(a0,a1,col,r=190,w=78,cx=360,cy=350):
    c=2*math.pi*r; ln=(a1-a0)/360*c-14
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{ln:.1f} {c-ln:.1f}" transform="rotate({a0-90+2} {cx} {cy})"/>'
P['r03']=poster('L','Həftə bitdi. <b>Nəticəni bilirsiniz?</b>','Gəlir, qəbul və yeni müştəri sayı bir hesabatda.',svg(f'''
 <ellipse cx="360" cy="640" rx="260" ry="34" fill="#0B2A8F" opacity=".22" filter="url(#bl)"/>
 <g filter="url(#sh)"><circle cx="360" cy="350" r="190" fill="none" stroke="#fff" stroke-width="78" opacity=".55"/>
 {seg(0,190,'url(#gB)')}{seg(190,285,'url(#gG)')}{seg(285,360,'#8DB0FF')}</g>
 <circle cx="360" cy="350" r="150" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="5"/>
 <text x="360" y="345" text-anchor="middle" font-family="Inter Display" font-weight="800" font-size="60" fill="#0B1B33">Həftə</text>
 <text x="360" y="392" text-anchor="middle" font-family="Inter" font-weight="600" font-size="28" fill="#3B4A60">hesabatı</text>''')
 +chip('left:620px;top:90px;transform:rotate(3deg)','32 qəbul','Bu həftə',(ic('<rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/>'),BLU))
 +chip('left:660px;top:260px;transform:rotate(-3deg)','7 yeni müştəri','',(ic('<circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6 7-6s7 2 7 6M19 8v6M16 11h6"/>'),GRN))
 +chip('left:610px;top:420px;transform:rotate(2deg)','Gəlir hesabatı','Gün · həftə · ay','','blue'),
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
