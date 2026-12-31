import json,re,os,shutil,html,asyncio
from PIL import Image
ROOT='/home/claude/tt'; OUT=ROOT+'/web'; SITE='https://trendtanks.com'; TODAY='2026-12-31'
shutil.rmtree(OUT,ignore_errors=True); os.makedirs(OUT+'/img'); os.makedirs(OUT+'/og')
O,K,MU='#ff4b24','#171717','#5b5b60'
LI='https://www.linkedin.com/company/93654765/'
def wa(t): from urllib.parse import quote; return 'https://wa.me/51959261300?text='+quote(t)
WA=wa('Hola, quiero información sobre cobertura en Trendtanks.')
svg=open(ROOT+'/logo.svg').read()
def logo(fg,mark):
    s=svg.replace('#FF4B24',mark).replace('#171717',fg)
    return re.sub(r' style="color:[^"]*"| data-d-component="svg"| font-family="-apple-system[^"]*"| font-weight="430"','',s)
open(OUT+'/logo.svg','w').write(logo(K,O)); open(OUT+'/logo-blanco.svg','w').write(logo('#ffffff',O))
ICON=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="{O}"/><text x="32" y="44" font-family="Arial Narrow,Arial" font-weight="700" font-size="32" text-anchor="middle" fill="#fff">TT</text></svg>'
open(OUT+'/favicon.svg','w').write(ICON)
REAL=['loreal','havaianas','siderperu','bbva','kfc','starbucks','spm','utec','gaming','tk1','tk2','tk3']
DIM={}
for n in REAL:
    im=Image.open(f'{ROOT}/img/{n}.jpg').convert('RGB'); im.save(f'{OUT}/img/{n}.jpg',quality=82,optimize=True); DIM[n]=im.size
    w,h=im.size; r=1200/630
    if w/h>r: nw=int(h*r); c=im.crop(((w-nw)//2,0,(w+nw)//2,h))
    else: nh=int(w/r); t=int((h-nh)*.4); c=im.crop((0,t,w,t+nh))
    c.resize((1200,630),Image.LANCZOS).save(f'{OUT}/og/{n}.jpg',quality=85)
e=lambda s:html.escape(s,quote=True)
CSS=f'''*{{box-sizing:border-box}}body{{margin:0;font-family:Oswald,'Arial Narrow',sans-serif;color:{K};background:#fff}}
a{{color:inherit;text-decoration:none}}img{{max-width:100%}}a:focus-visible{{outline:3px solid {O};outline-offset:2px}}
.w{{max-width:1200px;margin:0 auto;padding:0 24px}}
.top{{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;padding-top:22px;padding-bottom:16px}}
.logo{{width:420px;max-width:100%;display:block}}.logo img{{width:100%;display:block}}
.cta{{display:inline-block;background:{K};color:#fff;padding:14px 22px;font-weight:600;font-size:14px}}.cta.o{{background:{O}}}
nav{{background:{O};color:#fff}}nav .w{{display:flex;overflow-x:auto;white-space:nowrap;gap:0 30px;font-size:15px;font-weight:700}}
nav a{{padding:16px 0}}nav a[aria-current]{{box-shadow:inset 0 -4px 0 #fff}}
h1{{margin:8px 0 10px;font-size:clamp(28px,3.4vw,42px);line-height:1.18;font-weight:600}}
h2{{margin:44px 0 18px;padding-bottom:8px;border-bottom:3px solid {K};font-size:26px;font-weight:600}}
h3{{margin:6px 0;font-size:21px;line-height:1.28;font-weight:600}}
.dek{{margin:0;font-size:21px;line-height:1.4;font-weight:300;color:{MU};max-width:760px}}
.sec{{font-size:13px;font-weight:700;color:{O}}}.meta{{font-size:13px;color:{MU};margin-top:6px}}.meta a{{text-decoration:underline}}
.row{{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}}.main{{flex:3 1 640px;min-width:0}}.side{{flex:1 1 280px;min-width:0;display:flex;flex-direction:column;gap:18px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:28px}}
.ph{{display:block;width:100%;object-fit:cover;object-position:center 60%;background:#111}}.hero{{height:470px}}.card{{height:220px}}.vh{{height:300px}}
.p{{margin:8px 0;font-size:15px;line-height:1.5;color:{MU}}}.brief{{border-top:1px solid #d8d8dc;padding-top:14px}}
.body{{max-width:720px;font-size:19px;line-height:1.65;font-weight:300}}.body h2{{font-weight:600}}
.box{{background:#f4f4f5;padding:24px}}.ad{{background:{K};color:#fff;padding:24px;min-height:200px;display:flex;flex-direction:column;justify-content:flex-end;gap:8px}}
.band{{margin-top:44px;background:{O};color:#fff;padding:26px 30px;display:flex;flex-wrap:wrap;gap:14px 30px;align-items:center;justify-content:space-between;font-size:28px;font-weight:600}}
footer{{background:{K};color:#fff;margin-top:48px}}footer .w{{display:flex;flex-wrap:wrap;gap:24px 48px;justify-content:space-between;align-items:center;padding-top:36px;padding-bottom:36px}}
.wa{{position:fixed;right:18px;bottom:18px;background:#25d366;color:#08311a;padding:13px 18px;border-radius:40px;font-weight:600;font-size:14px}}
@media(max-width:640px){{.hero{{height:250px}}.dek{{font-size:18px}}}}'''
open(OUT+'/estilo.css','w').write(CSS)
NAV=[('Inicio','index.html'),('Eventos','eventos.html'),('Campañas','campanas.html'),('Premios','premios.html'),('Retail','retail.html'),('Agenda','agenda.html'),('Envía tu evento','envia-tu-evento.html'),('Cobertura y publicidad','cobertura.html')]
ORG={"@type":"Organization","@id":SITE+"/#org","name":"Trendtanks","url":SITE+"/","logo":SITE+"/logo.svg","sameAs":[LI]}
PAGES=[]
def url(f): return SITE+'/'+('' if f=='index.html' else f)
def page(f,title,desc,body,on=None,og='default',ld=(),typ='website'):
    PAGES.append(f)
    graph=[ORG,{"@type":"WebSite","name":"Trendtanks","url":SITE+"/","inLanguage":"es-PE","publisher":{"@id":SITE+"/#org"}}]+list(ld)
    if f!='index.html':
        graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Inicio","item":SITE+"/"},{"@type":"ListItem","position":2,"name":title,"item":url(f)}]})
    nav=''.join(f'<a href="{h}"'+(' aria-current="page"' if n==on else '')+f'>{n}</a>' for n,h in NAV)
    full=title if f=='index.html' else title+' | Trendtanks'
    doc=f'''<!doctype html>
<html lang="es-PE">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(full)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{'noindex' if f=='404.html' else 'index,follow,max-image-preview:large'}">
<link rel="canonical" href="{url(f)}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="Trendtanks" href="feed.xml">
<meta property="og:site_name" content="Trendtanks"><meta property="og:locale" content="es_PE"><meta property="og:type" content="{typ}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(f)}">
<meta property="og:image" content="{SITE}/og/{og}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{SITE}/og/{og}.jpg">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@300;400;600;700&display=swap">
<link rel="stylesheet" href="estilo.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False)}</script>
</head>
<body>
<header class="w top"><a class="logo" href="index.html"><img src="logo.svg" alt="Trendtanks, las marcas en movimiento"></a></header>
<nav aria-label="Secciones"><div class="w">{nav}</div></nav>
<main class="w">{body}</main>
<footer><div class="w"><a href="index.html" style="width:240px"><img src="logo-blanco.svg" alt="Trendtanks"></a><div style="display:flex;flex-wrap:wrap;gap:12px 28px"><a href="{WA}">WhatsApp +51 959 261 300</a><a href="{LI}">LinkedIn</a><a href="cobertura.html" style="color:{O}">Publicita con nosotros</a></div></div></footer>
<a class="wa" href="{WA}" aria-label="Escríbenos por WhatsApp">WhatsApp</a>
</body>
</html>
'''
    open(f'{OUT}/{f}','w').write(doc)
def img(n,alt,cls,eager=False):
    w,h=DIM[n]; return f'<img class="ph {cls}" src="img/{n}.jpg" alt="{e(alt)}" width="{w}" height="{h}"'+('' if eager else ' loading="lazy"')+'>'
def side():
    return f'<aside class="side"><a class="ad" href="{WA}"><span style="font-size:11px;opacity:.7">Publicidad</span><span style="font-size:28px;font-weight:600;line-height:1.1">Tu marca puede estar aquí</span><span style="color:{O};font-weight:700">Escríbenos</span></a></aside>'
BAND=f'<a class="band" href="envia-tu-evento.html"><span>¿Quieres que tu evento aparezca aquí?</span><span class="cta" style="background:#fff;color:{K}">Envíalo</span></a>'

# ---- contenido (solo hechos ya verificados) ----
N=[
 dict(f='loreal-beauty-boulevard-asia-verano-2027.html',sec='Campañas',img='loreal',
  t="L'Oréal abre un club de belleza en el Boulevard de Asia",
  d="Beauty Boulevard reúne a Garnier, Maybelline, L'Oréal Paris y Vogue en Asia y estará abierto hasta abril de 2027.",
  body=["L'Oréal abrió en el Boulevard de Asia un espacio temporal que junta cuatro de sus marcas: Garnier, Maybelline, L'Oréal Paris y Vogue.",
   "El recorrido tiene cuatro estaciones y un “Pasaporte de Belleza” para armar un look de verano, con looks de uñas de Vogue listos en 45 segundos.",
   "El pop-up funcionará hasta abril de 2027.",
   "El contexto: según COPECOH, de la Cámara de Comercio de Lima, el mercado peruano de belleza superó los S/ 5,000 millones en ventas en el primer semestre de 2026."],
  cred='Foto: vía Lima-VA',src=('Lima-VA','https://www.lima-va.com/2026/12/beauty-boulevard-llega-al-boulevard-de.html'),vids=['tk1','tk2','tk3']),
 dict(f='havaianas-sandalias-personalizadas-verano-2027.html',sec='Campañas',img='havaianas',
  t="Havaianas apuesta por sandalias personalizadas para el verano 2027",
  d="La marca propone charms, modelos para distintas edades y colaboraciones para el verano 2027.",
  body=["Havaianas apuesta por las sandalias personalizadas para el verano 2027 en el Perú.","La marca suma estaciones de charms para cambiar el aspecto de cada par: permanentes en sus tiendas propias y, en fechas especiales, en tiendas por departamento.","La línea infantil, que creció en el último año, trae modelos especiales y licencias como Disney y The Simpsons.","Entre sus colaboraciones figuran Isabel Marant, KidSuper y Zellerfeld, y sus activaciones incluyen eventos en playas y encuentros con artistas locales."],
  cred='Foto: vía Lima-VA',src=('Lima-VA','https://www.lima-va.com/2026/12/havaianas-apuesta-por-sandalias.html'),vids=[]),
 dict(f='siderperu-gran-premio-creatividad-empresarial-2026.html',sec='Premios',ev=True,img='siderperu',
  t="SIDERPERU gana el gran premio de Creatividad Empresarial 2026",
  d="La UPC entregó la distinción en una ceremonia el 18 de noviembre, por los 30 años del premio.",
  body=["SIDERPERU obtuvo el gran premio de Creatividad Empresarial 2026, que entrega la UPC.","La ceremonia se celebró el 18 de noviembre, en el año en que el premio cumple 30."],
  cred='Foto de archivo (gala 2025), vía Caretas',src=('Caretas','https://caretas.pe/economia/upc-premia-a-los-proyectos-mas-innovadores-del-peru-siderperu-obtiene-el-gran-premio-de-creatividad-empresarial-2026'),vids=[]),
 dict(f='bbva-tapp-peru-fase-piloto.html',sec='Lanzamientos',img='bbva',
  t="BBVA entra a la primera fase piloto de Tapp en el Perú",
  d="Tapp es la infraestructura de pagos que impulsa el Banco Central de Reserva.",
  body=["BBVA participa en la primera fase piloto de Tapp en el Perú.","Las pruebas con dinero real comenzaron el 23 de diciembre, con un grupo seleccionado de personas y bajo supervisión.","Tapp es la infraestructura de pagos que impulsa el Banco Central de Reserva."],
  cred='Foto: BBVA',src=('BBVA','https://www.bbva.com/es/pe/innovacion/bbva-avanza-en-la-integracion-tecnologica-de-tapp-en-peru/'),vids=[]),
]
L='https://www.tiktok.com/@'
V={'tk1':("Pop up de L'Oréal: plan de verano en Asia",L+'marycielo.bautista/video/7722694245609475350','Video: @marycielo.bautista en TikTok'),
 'tk2':('Un plan de belleza para el verano',L+'deborahmarrou/video/7723038442946448658','Video: @deborahmarrou en TikTok'),
 'tk3':('El look de verano en el pop up',L+'isabella_kam/video/7723287735154363700','Video: @isabella_kam en TikTok'),
 'kfc':('KFC: Champs Team Challenge 2026','https://lnkd.in/p/eq4-6tVZ','Video: Synchronie en LinkedIn'),
 'starbucks':('Camilo y Starbucks','https://lnkd.in/p/eB4qAVe9','Video: Synchronie en LinkedIn')}
def vids(ks): return '<div class="grid">'+''.join(f'<article><a href="{V[k][1]}">{img(k,V[k][0],"vh")}<h3>{e(V[k][0])}</h3></a><div class="meta"><a href="{V[k][1]}">{V[k][2]}</a></div></article>' for k in ks)+'</div>'
def card(x): return f'<article><a href="{x["f"]}">{img(x["img"],x["t"],"card")}</a><div class="meta"><a href="{x["src"][1]}">{x["cred"]}</a></div><div class="sec" style="margin-top:8px">{x["sec"]}</div><h3><a href="{x["f"]}">{e(x["t"])}</a></h3><p class="p">{e(x["d"])}</p><div class="meta">Fuente: <a href="{x["src"][1]}" target="_blank" rel="noopener">{x["src"][0]}</a></div></article>'
def brief(s,t,n,u): return f'<article class="brief"><div class="sec">{s}</div><h3>{e(t)}</h3><div class="meta"><a href="{u}">Fuente: {n}</a></div></article>'
def grid(x): return '<div class="grid">'+''.join(x)+'</div>'
PR='https://www.peru-retail.com/'
RET=[brief('Supermercados','Metro abre en Piura y llega a 70 locales en el Perú','Perú Retail, 30 dic.',PR+'metro-inaugura-nueva-tienda-y-alcanza-los-70-supermercados-en-peru-donde-se-ubica/'),
 brief('Supermercados','Wong inaugura dos locales en Lima y suma 23','Perú Retail, 24 dic.',PR+'wong-suma-dos-nuevos-supermercados-en-lima-y-alcanza-23-tiendas-en-peru-donde-se-ubican/'),
 brief('Conveniencia','Tambo llega a las 1,000 tiendas','Perú Retail, 23 dic.',PR+'tambo-marca-un-hito-al-alcanzar-las-1-000-tiendas-y-prepara-actividades-en-distintas-ciudades-del-pais/'),
 brief('Tiendas','Miniso abre su tienda 48 en The Square, Surco','Perú Retail, 16 dic.',PR+'miniso-alcanza-las-48-tiendas-en-peru-con-una-nueva-apertura-donde-esta-ubicada-y-que-ofrece/')]
PREM=[brief('Minería','Siemens, Metso, MSA y Orica destacan en el Ranking de Proveedores','Minería y Proyectos, 16 dic.','https://mineriayproyectos.com/mineria/2026/12/16/ranking-proveedores-mineria-2026-ganadores/'),
 brief('Seguridad','Volcan y Coimolache ganan la competencia nacional de rescate minero','Revista Seguridad Minera, dic.','https://revistaseguridadminera.com/eventos/campeones-rescate-minero-2026/'),
 brief('Certificación','Summa Gold supera la auditoría para renovar la ISO 14001:2026','Construnoticias, 1 dic.','https://construnoticias.com/2026/12/01/summa-gold-es-la-primera-minera-peruana-en-lograr-la-recertificacion-iso-140012026/')]
SOC=[brief('Sociales','BCD cierra el año con un cóctel para clientes y socios','T News, 15 dic.','https://tnews.com.pe/bcd-celebra-coctel-con-clientes/')]
AG=[('28 de enero 2027','Conferencia CCL y ESAN: negocios y desafíos económicos 2027','Cámara de Comercio de Lima','https://lacamara.pe/eventos/oportunidades-de-negocios-y-desafios-economicos-para-el-2027/'),
 ('18 y 19 de febrero 2027','Expo ISP Perú, en el Centro de Convenciones ESAN','sitio oficial de Expo ISP','https://expoispperu.com/'),
 ('11 al 13 de marzo 2027','Expo Proveedores, en el Centro de Exposiciones Jockey','registro oficial de Expo Proveedores','https://registro.expoproveedores.pe/'),
 ('12 al 14 de abril 2027','FIT Perú y el Mundo, en Miraflores','sitio oficial de FIT','https://fitperuyelmundo.com/')]
AGB=[brief(*a) for a in AG]
for x in N:
    para=''.join(f'<p>{e(p)}</p>' for p in x['body'])
    more=''.join(card(y) for y in N if y is not x)
    body=f'<div style="padding:26px 0 20px"><div class="sec">{x["sec"]}</div><h1>{e(x["t"])}</h1><p class="dek">{e(x["d"])}</p><div class="meta">Redacción Trendtanks · <time datetime="{TODAY}">31 de diciembre de 2026</time></div></div><div class="row"><article class="main">{img(x["img"],x["t"],"hero",True)}<div class="meta"><a href="{x["src"][1]}">{x["cred"]}</a></div><div class="body">{para}</div><div class="meta">Fuente: <a href="{x["src"][1]}">{x["src"][0]}</a></div>'+(f'<h2>Videos</h2>{vids(x["vids"])}' if x['vids'] else '')+f'</article>{side()}</div><h2>Más noticias</h2>{grid(more)}'
    page(x['f'],x['t'],x['d'],body,x['sec'],x['img'],[{"@type":"NewsArticle","headline":x['t'],"description":x['d'],"image":[f"{SITE}/og/{x['img']}.jpg"],"datePublished":TODAY+"T12:00:00-05:00","dateModified":TODAY+"T12:00:00-05:00","author":{"@id":SITE+"/#org"},"publisher":{"@id":SITE+"/#org"},"mainEntityOfPage":url(x['f']),"articleSection":x['sec'],"inLanguage":"es-PE","isBasedOn":x['src'][1]}],'article')
P={
 'antamina':('31 dic.','Antamina','Docentes de San Marcos, Áncash, culminan sus estudios del proyecto Yachakuy','7544411911870840832',''),
 'inchcape':('30 dic.','Inchcape','Inchcape celebra el fin de año con sus equipos en la región','7544024559352487938',''),
 'paccierre':('30 dic.','Pacífico Seguros','Pacífico cierra 2026 reconociendo a sus colaboradores','7544175302042677248','ekpTENMh'),
 'backus':('18 dic.','Backus','Brindis a bordo del B.A.P. Unión con líderes corporativos','7539772914817208320',''),
 'ibkawards':('17 dic.','Interbank','Learning Awards: Interbank reconoce a quienes se capacitaron','7539425173129764864','eXpzR9fX'),
 'hoc':('15 dic.','Hochschild','Hochschild celebra a sus mineros en la Unidad Inmaculada','7538610672654483456',''),
 'design':('11 dic.','Rimac','Design Nights cierra el año conversando sobre IA','7537200799051898880','eKj_6fkE'),
 'pdk':('6 dic.','PDK Constructora','PDK reúne a más de 800 colaboradores en su encuentro anual','7535408295222849537','e3avcfUc'),
 'lealtad':('4 dic.','Rimac','Lealtad Rimac 2026 reconoce a sus empresas clientes','7534626515053924354','e78wnpB2'),
 'hocferia':('27 nov.','Hochschild','Feria de Talento en HOC FEST 2026','7532127077190311937',''),
 'kfc':('19 nov.','KFC · producción de Synchronie','Champs Team Challenge 2026','7529287741080137728',''),
 'starbucks':('19 nov.','Starbucks · producción de Synchronie','Camilo y Starbucks','7529267081398288384',''),
 'pacsur':('29 dic.','Pacífico Seguros','Pacífico abre paradas de verano camino al sur','7543809334850338816','edNPjVT2'),
 'rimacverano':('28 dic.','Rimac','Rimac equipa y asegura a 600 salvavidas de Lima','7543297532550979584','ewUwUp3p'),
 'ibknavidad':('18 dic.','Interbank','Interbank celebra la Navidad con más de 1,500 niños','7539792603119149056','e9Uxq9ZU'),
 'pacaniquem':('30 dic.','Pacífico Seguros','Voluntariado navideño de Pacífico con los niños de Aniquem','7544149135248191488','eXGwS7i8'),
 'hangcha':('7 dic.','Inchcape','Dercomaq Perú, de Inchcape, gana el Best Contribution Award de Hangcha','7535797308018352128','')}
EVENTOS=['antamina','inchcape','paccierre','backus','ibkawards','hoc','design','pdk','lealtad','hocferia','kfc','starbucks']
PORTADA=['antamina','inchcape','paccierre','backus','ibkawards','hoc','design','pdk','kfc']
CAMP=['pacaniquem','pacsur','rimacverano','ibknavidad']
def post(k):
    f,emp,t,i,l=P[k]; u='https://lnkd.in/p/'+l if l else 'https://www.linkedin.com/feed/update/urn:li:ugcPost:'+i
    return f'<article><div class="sec">{emp}</div><h3>{e(t)}</h3><div class="meta">{f} 2026 · <a href="{u}" target="_blank" rel="noopener">Ver publicación en LinkedIn</a></div><iframe src="https://www.linkedin.com/embed/feed/update/urn:li:ugcPost:{i}?collapsed=1" title="Publicación de {e(emp)}: {e(t)}" loading="lazy" style="width:100%;height:560px;border:1px solid #d8d8dc;margin-top:10px" allowfullscreen></iframe></article>'
def posts(ks): return '<div class="grid" style="grid-template-columns:repeat(auto-fill,minmax(min(330px,100%),1fr))">'+''.join(post(k) for k in ks)+'</div>'
def head(h1,dek): return f'<div style="padding:26px 0 8px"><h1>{h1}</h1><p class="dek">{dek}</p></div>'
lead=N[0]
home=head('Eventos de las empresas','Encuentros, celebraciones y ceremonias, de lo más nuevo a lo más antiguo.')+posts(PORTADA)+'<p><a class="cta" href="eventos.html">Ver más eventos</a></p>'
home+=f'<h2>Campañas y lanzamientos</h2><div class="row"><div class="main"><a href="{lead["f"]}">{img("loreal",lead["t"],"hero")}</a><div class="meta">{lead["cred"]} · Fuente: <a href="{lead["src"][1]}">{lead["src"][0]}</a></div><h3><a href="{lead["f"]}">{e(lead["t"])}</a></h3><p class="p">{e(lead["d"])}</p></div>{side()}</div><div style="height:28px"></div>{posts(["pacsur","rimacverano","ibknavidad"])}<div style="height:28px"></div>{grid([card(x) for x in N if x["sec"] in ("Lanzamientos",) or x["img"]=="havaianas"])}'
home+=f'<h2>Premios y reconocimientos</h2>{posts(["hangcha"])}<div style="height:28px"></div>{grid(PREM)}<h2>Sociales</h2>{grid(SOC)}<h2>Agenda</h2>{grid(AGB)}{BAND}'
page('index.html','Trendtanks: eventos, campañas y marketing de empresas en Perú','Eventos, campañas de marketing, activaciones, lanzamientos y premios de las empresas en Perú y la región.',home,'Inicio','default')
page('eventos.html','Eventos y activaciones de empresas en Perú','Eventos empresariales, activaciones de marca y sus videos en Lima y el Perú.',head('Eventos y activaciones en Perú','Lo que las marcas organizan en Lima y el resto del país.')+posts(EVENTOS)+'<h2>Más notas</h2>'+grid([card(x) for x in N if x.get('ev')])+f'<h2>Sociales</h2>{grid(SOC)}{BAND}','Eventos','default')
page('campanas.html','Campañas de marketing y de verano 2027 en Perú','Campañas de marketing, activaciones de verano 2027 y lanzamientos de marcas en el Perú.',head('Campañas de marketing y lanzamientos','Campañas de verano 2027, activaciones y lanzamientos de las marcas en el Perú.')+grid([card(x) for x in N if x['sec'] in('Campañas','Lanzamientos')])+'<h2>Campañas en LinkedIn</h2>'+posts(CAMP)+f'<h2>Videos</h2>{vids(["tk1","tk2","tk3"])}'+BAND,'Campañas','havaianas')
page('premios.html','Premios y reconocimientos a empresas en Perú','Premios, rankings y certificaciones de empresas peruanas.',head('Premios y reconocimientos','Las empresas que fueron distinguidas.')+grid([card(x) for x in N if x['sec']=='Premios'])+'<h2>En LinkedIn</h2>'+posts(['hangcha'])+'<h2>Más reconocimientos</h2>'+grid(PREM)+BAND,'Premios','siderperu')
page('retail.html','Aperturas y noticias de retail en Perú','Nuevas tiendas y aperturas de supermercados y cadenas en el Perú.',head('Retail y aperturas','Tiendas que abren y cadenas que crecen.')+grid(RET)+BAND,'Retail')
evs=[("2027-01-28",None,AG[0][1],"Av. Giuseppe Garibaldi 396, Jesús María"),("2027-02-18","2027-02-19","Expo ISP Perú","Centro de Convenciones ESAN"),("2027-03-11","2027-03-13","Expo Proveedores","Centro de Exposiciones Jockey"),("2027-04-12","2027-04-14","FIT Perú y el Mundo","Miraflores")]
ld=[dict({"@type":"Event","name":n,"startDate":s,"location":{"@type":"Place","name":p,"address":{"@type":"PostalAddress","addressLocality":"Lima","addressCountry":"PE"}}},**({"endDate":f_} if f_ else {})) for s,f_,n,p in evs if p]
page('agenda.html','Agenda de eventos empresariales en Lima 2027','Conferencias, ferias y exposiciones de negocios en Lima, con fecha, lugar y fuente.',head('Agenda de eventos empresariales en Lima 2027','Conferencias y ferias de negocios. Confirma fechas con el organizador antes de ir.')+grid(AGB)+BAND,'Agenda','default',ld)
serv=[('Nota de tu evento o campaña','Envíanos la nota de prensa, fotos y video. La publicamos en la web y en LinkedIn.'),('Artículo y entrevista','Un artículo completo con las voces de tu empresa.'),('Cobertura en el evento','Fotos, video resumen y declaraciones desde el lugar.'),('Espacios publicitarios','Franjas, avisos laterales y auspicio de secciones.')]
page('cobertura.html','Cobertura de eventos y publicidad para empresas y agencias','Cobertura de eventos, notas, entrevistas y publicidad para empresas y agencias en Lima.',head('Tu evento merece ser visto','Cobertura y publicidad para empresas y agencias. El contenido pagado se marca como patrocinado.')+grid([f'<article class="brief"><h3>{t}</h3><p class="p">{d}</p></article>' for t,d in serv])+f'<p style="margin-top:30px"><a class="cta o" href="{WA}">Cotizar por WhatsApp</a></p>','Cobertura y publicidad')
page('404.html','Página no encontrada','Esta página no existe.',head('Esta página no existe','<a href="index.html" style="text-decoration:underline">Volver a la portada</a>'))
css='width:100%;font:300 17px Oswald,Arial Narrow,sans-serif;padding:12px;border:1px solid #9a9aa0;margin-top:4px'
F=[('empresa', 'Empresa o agencia', 'input', True), ('responsable', 'Persona responsable: nombre y apellido', 'input', True), ('cargo', 'Cargo', 'input', True), ('correo', 'Correo de contacto', 'input', True), ('celular', 'Celular', 'input', True), ('evento', 'Nombre del evento o campaña', 'input', True), ('fecha', 'Fecha y lugar', 'input', True), ('nota', 'Nota de prensa (pega el texto)', 'textarea', True), ('fotos', 'Enlace a las fotos (Drive, WeTransfer, etc.)', 'input', False), ('video', 'Enlace a videos', 'input', False)]
inputs=''.join(f'<label style="display:block;margin-top:16px;font-weight:600">{l}'+('' if r else ' (opcional)')+(f'<textarea id="{i}" rows="8" style="{css}"'+(' required' if r else '')+'></textarea>' if t=='textarea' else f'<input id="{i}" style="{css}"'+(' type="email"' if i=='correo' else ' type="tel"' if i=='celular' else '')+(' required' if r else '')+'>')+'</label>' for i,l,t,r in F)
js="""<script>
const F=[%s];
function armar(){return F.map(([i,l])=>{const v=document.getElementById(i).value.trim();return v?l+': '+v:''}).filter(Boolean).join('\\n\\n')}
document.getElementById('f').addEventListener('submit',ev=>{ev.preventDefault();window.open('https://wa.me/51959261300?text='+encodeURIComponent('Quiero que mi evento aparezca en Trendtanks.\\n\\n'+armar()+'\\n\\nConfirmo como responsable que la información es correcta y que puedo compartir este material.'),'_blank')})
</script>""" % ','.join("['%s','%s']"%(i,l.split(' (')[0]) for i,l,t,r in F)
page('envia-tu-evento.html','Publica tu evento en Trendtanks','Envía la nota de prensa, fotos y videos de tu evento o campaña a Trendtanks.',head('¿Quieres que tu evento aparezca aquí?','Completa los datos y se abrirá WhatsApp con todo listo para enviar.')+'<ol class="dek" style="padding-left:22px"><li>Envías la información.</li><li>Confirmamos los datos con la persona responsable.</li><li>Te mostramos una vista previa.</li><li>Publicamos solo cuando la apruebes.</li></ol>'+f'<form id="f" style="max-width:720px">{inputs}<label style="display:flex;gap:10px;align-items:flex-start;margin-top:20px"><input type="checkbox" id="ok" required style="margin-top:5px"><span>Soy la persona responsable de este envío, confirmo que la información es correcta, que tengo derecho a compartir este material y acepto que me contacten para verificarlo.</span></label><p class="p">Para las fotos, comparte un enlace o adjúntalas en el mismo chat de WhatsApp. Envía solo material que tengas derecho a compartir.</p><button class="cta o" style="border:0;cursor:pointer;font-family:inherit">Enviar por WhatsApp</button></form>'+js,'Envía tu evento')
pub=[p for p in PAGES if p!='404.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{url(p)}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in pub)+'</urlset>\n')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
open(OUT+'/feed.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Trendtanks</title><link>'+SITE+'/</link><description>Eventos, campañas y marketing de empresas en Perú</description><language>es-PE</language>'+''.join(f'<item><title>{e(x["t"])}</title><link>{url(x["f"])}</link><guid>{url(x["f"])}</guid><description>{e(x["d"])}</description><pubDate>Thu, 31 Dec 2026 12:00:00 -0500</pubDate></item>' for x in N)+'</channel></rss>\n')
