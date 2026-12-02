import json
from datetime import datetime,timezone
# file, title, blob, ink, italic line, roman line, size_it, size_ro, kicker, pill, footL, footR, stars
B=[
('MerryGilded','Merry Christmas · Gilded','802e7ae85507d5c53bc715c518498bb0','#ffffff','MERRY','CHRISTMAS',168,130,'WITH LOVE','AND A HAPPY NEW YEAR','2026','GILDED',[(112,222,66),(548,462,28)]),
('Holidays','Happy Holidays · Flare','b05e2a2508d621ca48acc3cdab88c263','#ffffff','HAPPY','HOLIDAYS',172,146,'FROM OUR HOME TO YOURS','WISHING YOU A BRIGHT ONE','2026','FLARE',[(124,224,66),(540,466,30)]),
('Greetings','Season’s Greetings · Evergreen','cd3390a82ee979a2a5b2066f3963f4d4','#ffffff','SEASON’S','GREETINGS',150,128,'WARMEST WISHES','TO YOU AND YOURS','2026','EVERGREEN',[(72,224,54),(556,466,28)]),
('MerryVoltage','Merry Christmas · Voltage','86bca9773bcc9a5cb8f8954865f89959','#ffffff','MERRY','CHRISTMAS',168,130,'DECEMBER 25','EAT, DRINK AND BE MERRY','2026','VOLTAGE',[(112,222,66),(548,462,28)]),
('PeaceJoy','Peace & Joy · Cranberry','98e57a5d6560ec3a29448f5f83f9f79d','#ffffff','PEACE','&amp; JOY',180,180,'THIS SEASON AND ALWAYS','WITH ALL OUR LOVE','2026','CRANBERRY',[(112,220,64),(520,480,30)]),
('NewYear','Happy New Year · Midnight','b9bf7f46b21df97e087362aa9711d68f','#ffffff','HAPPY','NEW YEAR',172,140,'CHEERS TO WHAT COMES NEXT','SEE YOU AT MIDNIGHT','2027','SILENT NIGHT',[(124,224,66),(550,466,28)]),
]
def star(x,y,s,c,glow):
    return f'<svg aria-hidden="true" width="{s}" height="{s}" viewBox="-50 -50 100 100" style="position:absolute;left:{x-s//2}px;top:{y-s//2}px;filter:drop-shadow(0 0 8px {glow})"><path d="M0,-50 C2,-9 9,-2 50,0 C9,2 2,9 0,50 C-2,9 -9,2 -50,0 C-9,-2 -2,-9 0,-50Z" fill="{c}"/></svg>'
boards={};order=[]
for i,(f,title,blob,ink,it,ro,si,sr,kick,pill,fl,fr,stars) in enumerate(B):
    light=f=='Frost'
    glow='rgba(255,255,255,0.9)' if light else 'rgba(255,255,255,0.55)'
    shadow='0 0 4px rgba(255,255,255,0.85), 0 0 14px rgba(255,255,255,0.7), 0 0 34px rgba(255,255,255,0.5), 0 0 60px rgba(255,255,255,0.3)'
    star_c='#ffffff'
    html=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&amp;display=swap">
<style>body{{margin:0}}</style>
</helmet>
<div style="position:relative;width:640px;height:800px;overflow:hidden;color:{ink};font-family:'Instrument Serif', Georgia, serif">
<img src="/_blob/{blob}" alt="" style="position:absolute;left:0;top:0;width:640px;height:800px;object-fit:cover">
{''.join(star(x,y,s,star_c,glow) for x,y,s in stars)}
<div style="position:absolute;left:40px;top:40px;width:560px;text-align:center;font-style:italic;font-size:18px;letter-spacing:0.18em;text-shadow:0 1px 6px rgba(0,0,0,0.6)">{kick}</div>
<h1 style="position:absolute;left:0;top:212px;width:640px;margin:0;text-align:center;font-weight:400;text-shadow:{shadow}">
<span style="display:block;font-style:italic;font-size:{si}px;line-height:1;white-space:nowrap">{it}</span>
<span style="display:block;font-size:{sr}px;line-height:1;white-space:nowrap">{ro}</span>
</h1>
<div style="position:absolute;left:0;top:660px;width:640px;display:flex;justify-content:center">
<div style="border:1px solid {ink};border-radius:999px;padding:11px 30px;font-size:17px;letter-spacing:0.14em;text-shadow:0 1px 6px rgba(0,0,0,0.6)">{pill}</div>
</div>
<div style="position:absolute;left:40px;top:744px;width:560px;display:flex;justify-content:space-between;font-size:17px;letter-spacing:0.14em;text-shadow:0 1px 6px rgba(0,0,0,0.6)"><span>{fl}</span><span>{fr}</span></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":640,"height":800}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    open(f'project/{f}.dc.html','w').write(html)
    boards[f+'.dc.html']={"x":(i%3)*720,"y":3680+(i//3)*920,"w":640,"h":800,"title":title}
    order.append(f+'.dc.html')
c=json.load(open('project/canvas.json'))
c['boards'].update(boards); c['order']+=[o for o in order if o not in c['order']]
json.dump(c,open('project/canvas.json','w'))
