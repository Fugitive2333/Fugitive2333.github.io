import math,json,os
HERE=os.path.dirname(os.path.abspath(__file__))
W='https://fugitive7.wordpress.com/wp-content/uploads/'
SG=(1.29,103.85)
def hav(a,b):
    r=6371;p=math.pi/180
    d=math.sin((b[0]-a[0])*p/2)**2+math.cos(a[0]*p)*math.cos(b[0]*p)*math.sin((b[1]-a[1])*p/2)**2
    return round(2*r*math.asin(math.sqrt(d)))
# place, country, lat, lon, image, extra-class
L="photos/"
photos=[
 ("Jeju","South Korea",33.50,126.53,L+"jeju.jpg"),
 ("Peterlee","England",54.76,-1.33,L+"peterlee.jpg"),
 ("Hong Kong","Hong Kong",22.32,114.17,L+"hongkong.jpg"),
 ("Tokyo","Japan",35.68,139.69,L+"tokyo-cathedral.jpg"),
 ("Tokyo","Japan",35.68,139.69,L+"tokyo-tower.jpg"),
 ("Tokyo","Japan",35.68,139.69,L+"tokyo-metro.jpg"),
 ("Singapore","Singapore",1.29,103.85,L+"singapore.jpg"),
 ("Giza","Egypt",29.98,31.13,L+"giza.jpg"),
 ("Bali","Indonesia",-8.50,115.26,L+"bali-sunset.jpg"),
 ("Bali","Indonesia",-8.50,115.26,L+"bali-paddy.jpg"),
 ("Bali","Indonesia",-8.50,115.26,L+"bali-dusk.jpg"),
 ("Sydney","Australia",-33.87,151.21,L+"sydney-pool.jpg"),
 ("Sydney","Australia",-33.87,151.21,L+"sydney-bridge.jpg"),
 ("Sydney","Australia",-33.87,151.21,L+"sydney-opera.jpg"),
 ("Lisbon","Portugal",38.72,-9.14,"2023/03/img_0136.jpg?w=1200"),
 ("Scarborough","England",54.28,-0.40,"2023/03/img_7060-2-edited-1.jpg?w=1200"),
 ("Hebei","China",38.04,114.51,"2021/12/img_3280.jpg?w=1200"),
 ("Paris","France",48.86,2.35,"2023/03/img_1660-edited.jpg?w=1200"),
 ("Tibet","China",29.65,91.10,"2021/12/img_5613.jpg?w=1200"),
]
projects=[
 ("Made, un-made, remade","Project P2","Built around reclaimed material, and shown in a 2022 exhibition at school.","2021/12/section-e5b08fe59bbe.jpg?w=1200","wide dark"),
 ("Garden in Iceland","Project P1","A tropical garden, set in Iceland.","2021/12/img_7638.jpg.jpg?w=1200",""),
 ("Community","Project P3","Housing for several generations living side by side.","2021/12/image.png?w=1200",""),
 ("Library","Project P2","A library for the neighbourhood.","2021/12/screenshot-2021-12-22-010253.png?w=1000","wide"),
]
NOTES={'jeju.jpg': 'Tangerines ripening behind a stone wall.', 'peterlee.jpg': 'A concrete pavilion over a pond, and everyone queuing to photograph it.', 'hongkong.jpg': 'A timber frame sitting in a concrete stairwell.', 'tokyo-cathedral.jpg': 'Raw concrete, wooden pews, a floor worth the trip.', 'tokyo-tower.jpg': 'The tower, shot from the grass.', 'tokyo-metro.jpg': 'The carriage, tilted a little off true.', 'singapore.jpg': 'The CBD, far enough away to look calm.', 'giza.jpg': 'Camels, haze, and Cairo somewhere behind.', 'bali-sunset.jpg': 'Low tide, sunset, a lot of running about.', 'bali-paddy.jpg': 'A rice paddy, one umbrella, nowhere to be.', 'bali-dusk.jpg': 'The last blue before dark.', 'sydney-pool.jpg': 'A sea pool taking the full swell.', 'sydney-bridge.jpg': 'The Harbour Bridge, with a cruise ship in the way.', 'sydney-opera.jpg': 'The Opera House at dusk.'}
def note(f): return NOTES.get(f.split("/")[-1],"")
def img(p,alt,eager=False):
    return f'<img src="{p if p.startswith("photos/") else W+p}" alt="{alt}" {"" if eager else "loading=lazy "}referrerpolicy="no-referrer" onerror="this.remove()">'
P=''.join(f'<figure class="pj {c}" data-lb="{W+f}" data-cap="{t}, {d}"><div class="pjimg">{img(f,t)}</div><figcaption><b>{t}</b><span>{d}</span><i>{m}</i></figcaption></figure>' for t,m,d,f,c in projects)
def cap(n,c,f):
    t=n if n==c else n+", "+c
    return t+(". "+note(f) if note(f) else "")
G=''.join(f'<figure class="ph" data-c="{c}" data-lb="{f if f.startswith("photos/") else W+f}" data-cap="{cap(n,c,f)}">{img(f,note(f) or n)}<figcaption><b>{n}</b>{"" if n==c else "<small>"+c+"</small>"}{"<em>"+note(f)+"</em>" if note(f) else ""}</figcaption></figure>' for n,c,la,lo,f in photos)
seen=set();places=[("Beijing","China",39.90,116.40,None)]+[p for p in photos if not (p[0] in seen or seen.add(p[0]) or p[0]=='Singapore')]+[("Toronto","Canada",43.65,-79.38,None),("Sheffield","England",53.38,-1.47,None)]
rows=sorted(((hav(SG,(la,lo)),n,c) for n,c,la,lo,f in places),reverse=True)
mx=rows[0][0]
D=''.join(f'<li style="--w:{k/mx:.3f}"><span>{n}{'' if n==c else '<small>'+c+'</small>'}</span><em>{k:,} km</em></li>' for k,n,c in rows)
cs=[]
for p in photos:
    if p[1] not in cs: cs.append(p[1])
chips=''.join(f'<button class="chip" data-f="{c}">{c}</button>' for c in cs)

# ---- map pins (cluster places in the same country within 4 degrees)
pl={}
for n,c,la,lo,f in photos:
    pl.setdefault((n,c),[la,lo,0]);pl[(n,c)][2]+=1
cl=[]
for (n,c),(la,lo,k) in pl.items():
    for q in cl:
        if q['c']==c and abs(q['la']-la)<4 and abs(q['lo']-lo)<4:
            q['n'].append(n);q['k']+=k;q['la']=(q['la']+la)/2;q['lo']=(q['lo']+lo)/2;break
    else: cl.append({'n':[n],'c':c,'la':la,'lo':lo,'k':k})
pins=''
for q in cl:
    x=(q['lo']+180)/.36;y=(84-q['la'])/.36
    nm=' & '.join(q['n']); nm=nm if q['n']!=[q['c']] else nm
    label=nm if nm==q['c'] else nm+', '+q['c']
    txt=f"{label}, {q['k']} photo{'s' if q['k']>1 else ''}"
    r=6+q['k']*1.4
    pins+=f'<g class="pin" tabindex="0" role="button" aria-label="{txt}" data-c="{q["c"]}" data-t="{txt}" transform="translate({x:.1f} {y:.1f})"><circle class="hit" r="26"/><circle class="ring" r="{r:.1f}"/><circle class="dot" r="{r:.1f}"/></g>'
MAP='<div class="mscroll" id="ms"><svg id="wm" class="wm" viewBox="0 0 1000 394.4" role="group" aria-label="World map of photo locations"><path class="land" d="'+open(os.path.join(HERE,'land.txt')).read()+'"/>'+pins+'<g id="gl"></g></svg></div>'
POOL=json.dumps([[f,n,c,la,lo] for n,c,la,lo,f in photos if f.startswith('photos/')],ensure_ascii=False)
t=open(os.path.join(HERE,'template.html')).read()
for k,v in (('__MAP__',MAP),('__POOL__',POOL),('__P__',P),('__G__',G),('__CHIPS__',chips),('__NPH__',str(len(photos))),('__NPL__',str(len({p[0] for p in photos}))),('__NP__',str(len({p[0] for p in photos}|{'Beijing','Toronto','Sheffield'}))),('__HERO__',img('2020/06/img_3355.jpg?w=1800','Red palace door, cover photograph',True))):
    t=t.replace(k,v)
open(os.path.join(HERE,'..','index.html'),'w').write(t)
