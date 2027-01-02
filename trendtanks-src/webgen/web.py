import json,re,os,shutil,html,asyncio
from PIL import Image
ROOT='/home/claude/tt'; OUT=ROOT+'/web'; SITE='https://trendtanks.com'; TODAY=__import__('datetime').datetime.now(__import__('zoneinfo').ZoneInfo('America/Lima')).date().isoformat()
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
for n in ('icono-whatsapp.png','icono-linkedin.png'): shutil.copy(f'{ROOT}/img/{n}',f'{OUT}/{n}')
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
.ph{{display:block;width:100%;object-fit:cover;object-position:center 60%;background:#111}}.hero{{height:440px}}.art{{height:auto;max-height:560px}}.tall{{object-fit:contain;background:#f4f4f5}}.th{{width:130px;height:98px;flex:none}}.mini{{display:flex;gap:14px;border-top:1px solid #d8d8dc;padding-top:16px}}.mini:first-child{{border-top:0;padding-top:0}}.mini h3{{font-size:17px;margin:4px 0}}.mini .meta{{margin-top:0}}h3.big{{font-size:30px}}.more{{font-size:14px;font-weight:700;color:{O}}}.card{{height:220px}}.vh{{height:300px}}
.p{{margin:8px 0;font-size:15px;line-height:1.5;color:{MU}}}.brief{{border-top:1px solid #d8d8dc;padding-top:14px}}
.body{{max-width:720px;font-size:19px;line-height:1.65;font-weight:300}}.body h2{{font-weight:600}}
.box{{background:#f4f4f5;padding:24px}}.ad{{background:{K};color:#fff;padding:24px;min-height:200px;display:flex;flex-direction:column;justify-content:flex-end;gap:8px}}
.band{{margin-top:44px;background:{O};color:#fff;padding:26px 30px;display:flex;flex-wrap:wrap;gap:14px 30px;align-items:center;justify-content:space-between;font-size:28px;font-weight:600}}
footer{{background:{K};color:#fff;margin-top:48px}}footer .w{{display:flex;flex-wrap:wrap;gap:24px 48px;justify-content:space-between;align-items:center;padding-top:36px;padding-bottom:36px}}
.wa{{position:fixed;right:18px;bottom:18px;background:#25d366;width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 10px rgba(0,0,0,.25)}}
@media(max-width:640px){{.hero{{height:250px}}.dek{{font-size:18px}}}}'''
open(OUT+'/estilo.css','w').write(CSS)
NAV=[('Inicio','index.html'),('Eventos','eventos.html'),('Campañas','campanas.html'),('Premios','premios.html'),('Retail','retail.html'),('Agenda','agenda.html'),('Envía tu evento','envia-tu-evento.html'),('Cobertura y publicidad','cobertura.html')]
ORG={"@type":"Organization","@id":SITE+"/#org","name":"Trendtanks","url":SITE+"/","logo":SITE+"/logo.svg","sameAs":[LI]}
# Google Analytics (propiedad Trendtanks, cuenta MNRY): visitas y clics en publicidad
GA="""<div id="aviso" hidden style="position:fixed;left:12px;bottom:84px;z-index:9;max-width:330px;background:#171717;color:#fff;padding:16px;font-size:15px;line-height:1.4">Usamos cookies de Google Analytics para contar las visitas.<div style="display:flex;gap:10px;margin-top:10px"><button id="av-ok" style="font:inherit;font-weight:600;border:0;background:#ff4b24;color:#fff;padding:8px 14px;cursor:pointer">Entendido</button><button id="av-no" style="font:inherit;border:1px solid #fff;background:none;color:#fff;padding:8px 14px;cursor:pointer">No medirme</button></div></div>
<script>
(function(){
var ID='G-WTQS2QXP4V',K='tt-medicion',v=null;try{v=localStorage.getItem(K)}catch(e){}
var a=document.getElementById('aviso');if(!v)a.hidden=false;
function guardar(x){try{localStorage.setItem(K,x)}catch(e){}a.hidden=true;window['ga-disable-'+ID]=(x==='no')}
document.getElementById('av-ok').onclick=function(){guardar('si')};document.getElementById('av-no').onclick=function(){guardar('no')};
if(v==='no'||!/(^|\\.)trendtanks\\.com$/.test(location.hostname))return;
var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+ID;document.head.appendChild(s);
window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};gtag('js',new Date());gtag('config',ID);
document.addEventListener('click',function(ev){var l=ev.target.closest('a');if(!l)return;
var n=l.classList.contains('ad')?'clic_publicidad':(l.href.indexOf('wa.me')>-1?'clic_whatsapp':null);
if(n)gtag('event',n,{pagina:location.pathname})});
})();
</script>"""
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
<header class="w top" style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:nowrap"><a class="logo" href="index.html" style="min-width:0;flex:0 1 auto"><img src="logo.svg" alt="Trendtanks, las marcas en movimiento"></a><div style="display:flex;gap:6px;align-items:center"><a href="buscar.html" aria-label="Buscar" title="Buscar" style="display:inline-flex;padding:10px;color:inherit"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg></a></div></header>
<nav aria-label="Secciones"><div class="w">{nav}</div></nav>
<main class="w">{body}</main>
<footer style="padding-bottom:96px"><div class="w"><a href="index.html" style="width:240px"><img src="logo-blanco.svg" alt="Trendtanks"></a><div style="display:flex;flex-wrap:wrap;gap:12px 28px"><a href="{WA}" aria-label="WhatsApp +51 959 261 300" style="display:inline-flex;align-items:center;gap:8px"><span style="display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;background:#25d366"><img src="icono-whatsapp.png" alt="" width="19" height="19"></span>+51 959 261 300</a><a href="{LI}" aria-label="Trendtanks en LinkedIn" title="LinkedIn" style="display:inline-flex;align-items:center"><img src="icono-linkedin.png" alt="LinkedIn" width="28" height="26"></a><a href="cobertura.html" style="color:{O}">Publicita con nosotros</a><a href="nosotros.html">Nosotros</a><a href="privacidad.html">Privacidad</a></div></div></footer>
<a class="wa" href="{WA}" aria-label="Escríbenos por WhatsApp"><img src="icono-whatsapp.png" alt="" width="36" height="36" style="display:block"></a>
{GA}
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

# clave: (fecha, marca, título, sumilla, [párrafos], fuente, enlace, corto del lnkd)
def LI_(i,l=''): return 'https://lnkd.in/p/'+l if l else 'https://www.linkedin.com/feed/update/urn:li:ugcPost:'+i
def it(f,m,t,d,b,src,u,vid=False): return dict(fecha=f,marca=m,t=t,d=d,body=[d]+b,src=(src,u),vid=vid)
I={
'antamina':it('31 dic.','Antamina','Docentes de San Marcos, Áncash, culminan sus estudios con el proyecto Yachakuy','162 docentes terminaron un diplomado y 77 obtuvieron una segunda especialidad.',['El diplomado, de la Universidad Continental, tuvo 384 horas académicas y abordó tecnologías de la información, inteligencia artificial y habilidades socioemocionales. La segunda especialidad en entornos virtuales, de la Universidad César Vallejo, tuvo 800 horas.','La Municipalidad Distrital de San Marcos y Antamina impulsan el proyecto mediante Obras por Impuestos, con Gilat Networks como ejecutor. Abarca 35 instituciones educativas.'],'Antamina en LinkedIn',LI_('7544411911870840832')),
'inchcape':it('30 dic.','Inchcape','Inchcape celebra el fin de año con sus equipos en la región','Los equipos de Inchcape Américas se reunieron en celebraciones en los distintos países.',['No fue una sola reunión: hubo múltiples celebraciones en distintos países, pensadas para compartir, celebrar lo conseguido y dar las gracias a quienes lo hicieron posible.','La empresa planteó el cierre de 2026 como una pausa para reconocer el aporte de cada colaborador y el trabajo en equipo que le permite seguir avanzando.','En las imágenes publicadas se ven equipos reunidos para la ocasión; en la principal aparece el rótulo “One Inchcape Stars” y varios colaboradores posan con sus diplomas de reconocimiento.','El mensaje termina con un agradecimiento a los “Inchcapers”, como llaman a su gente, por su compromiso, y con el deseo de un 2027 con nuevas oportunidades para crecer y muchos motivos para celebrar. Lo acompaña la etiqueta #TransformandoElMañanaJuntos.'],'Inchcape Américas en LinkedIn',LI_('7544024559352487938')),
'paccierre':it('30 dic.','Pacífico Seguros','Pacífico cierra 2026 reconociendo a sus colaboradores','La aseguradora despidió el año destacando el talento y compromiso de su equipo.',[],'Pacífico Seguros en LinkedIn',LI_('','ekpTENMh'),True),
'backus':it('18 dic.','Backus','Brindis a bordo del B.A.P. Unión con líderes corporativos','Backus y Cusqueña celebraron el regreso del buque a Lima con una experiencia cervecera.',['El encuentro reunió a líderes corporativos y de opinión a bordo del B.A.P. Unión.'],'Backus en LinkedIn',LI_('7539772914817208320'),True),
'ibkawards':it('17 dic.','Interbank','Learning Awards: Interbank reconoce a quienes se capacitaron','El banco distinguió a los colaboradores que completaron sus programas de aprendizaje.',[],'Interbank en LinkedIn',LI_('','eXpzR9fX'),True),
'hoc':it('15 dic.','Hochschild','Hochschild celebra a sus mineros en la Unidad Inmaculada','Una jornada para reconocer el esfuerzo de quienes hacen posible la operación.',['La empresa reunió a sus equipos en la Unidad Inmaculada para celebrar y agradecer el trabajo de sus mineros.'],'Hochschild en LinkedIn',LI_('7538610672654483456'),True),
'design':it('11 dic.','Rimac','Design Nights cierra el año conversando sobre IA','La última edición de 2026 trató cómo la inteligencia artificial cambia el trabajo y el diseño.',['Milagros Justo, Alvaro Agurto Vargas y Felipe Alva Jann, del equipo de experiencia de Rimac, contaron cómo han incorporado la IA en el día a día.','En el segundo bloque participaron Tatiana Leon (kamai lab), Eduardo Marisca (Mutaciones) y Natalia Ferraro (La Victoria Lab).'],'Rimac en LinkedIn',LI_('','eKj_6fkE')),
'pdk':it('6 dic.','PDK Constructora','PDK reúne a más de 800 colaboradores en su encuentro anual','El Encuentro 2026 Somos Fuerza PDK juntó a los equipos operativos el 5 de diciembre.',['La jornada tuvo dinámicas y competencias de integración, y celebró a los más de 100 Embajadores Fuerza PDK.','En el escenario se reconoció el desempeño en cuatro categorías, entre ellas seguridad y liderazgo.'],'PDK Constructora en LinkedIn',LI_('','e3avcfUc'),True),
'influencer':it('3 nov.','Mercado Negro · producción de Maximo Publicidad','Top Influencer Program reúne a más de 500 personas','Una jornada sobre el presente y futuro del influencer marketing, con after office al cierre.',['El Top Influencer Program convocó a profesionales del marketing, creadores de contenido y especialistas para conocer tendencias y casos.','La producción estuvo a cargo de Maximo Publicidad, que coordinó el ingreso de más de 500 asistentes y el montaje de los auspiciadores.'],'Maximo Publicidad en Instagram','https://www.instagram.com/reel/DfS02Czivyg/',True),
'lealtad':it('4 dic.','Rimac','Lealtad Rimac 2026 reconoce a sus empresas clientes','La segunda edición del evento destacó a las empresas que se han mantenido con la aseguradora.',[],'Rimac en LinkedIn',LI_('','e78wnpB2'),True),
'hocferia':it('27 nov.','Hochschild','Feria de Talento en HOC FEST 2026','Colaboradores de distintas sedes conocieron oportunidades de crecimiento y nuevas competencias.',['La feria, parte de HOC FEST 2026, también destacó los reconocimientos llamados Hechos de Oro.'],'Hochschild en LinkedIn',LI_('7532127077190311937')),
'kfc':it('19 nov.','KFC · producción de Synchronie','KFC vive su Champs Team Challenge 2026','Video del encuentro, producido por la agencia Synchronie.',[],'Synchronie en LinkedIn','https://lnkd.in/p/eq4-6tVZ',True),
'starbucks':it('19 nov.','Starbucks · producción de Synchronie','Camilo y Starbucks','Video de la experiencia, producida por la agencia Synchronie.',[],'Synchronie en LinkedIn','https://lnkd.in/p/eB4qAVe9',True),
'pacaniquem':it('30 dic.','Pacífico Seguros','Voluntariado navideño de Pacífico con los niños de Aniquem','Voluntarios de la aseguradora compartieron juegos, bailes y regalos.',['La visita fue a Aniquem, Asociación de Ayuda al Niño Quemado, que trabaja en la rehabilitación de niños y adolescentes con quemaduras.'],'Pacífico Seguros en LinkedIn',LI_('','eXGwS7i8')),
'pacsur':it('29 dic.','Pacífico Seguros','Pacífico abre paradas de verano camino al sur','Sus Toriestaciones en Santa María y Bujama atienden de viernes a domingo.',['Las paradas ofrecen un espacio para refrescarse y cuentan con Pacífico Asiste las 24 horas.'],'Pacífico Seguros en LinkedIn',LI_('','edNPjVT2'),True),
'rimacverano':it('19 dic.','Rimac','Rimac asegura y equipa a 600 salvavidas de la Policía','La aseguradora convirtió los recursos de su campaña de verano en 600 seguros de vida y 600 uniformes.',['La entrega es para la Unidad de Salvataje de la Policía Nacional del Perú, que en 2025 realizó más de 1,600 rescates en las playas de Lima.','Su labor también se extiende al norte del país, donde los rescatistas apoyan a las comunidades afectadas por el Fenómeno El Niño.','Para Patricia Cortez, gerenta de Sostenibilidad y Asuntos Corporativos de Rimac, «la sostenibilidad no se trata solo de grandes compromisos», sino de decisiones con impacto real en la vida de las personas.'],'Patricia Cortez (Rimac) en LinkedIn','https://www.linkedin.com/feed/update/urn:li:activity:7540067136967188481/'),
'ibknavidad':it('18 dic.','Interbank','Interbank celebra la Navidad con más de 1,500 niños','El banco reunió a los hijos y familias de sus colaboradores.',[],'Interbank en LinkedIn',LI_('','e9Uxq9ZU')),
'hangcha':it('7 dic.','Inchcape','Dercomaq Perú, de Inchcape, gana un premio mundial de Hangcha','Recibió el Best Contribution Award, entre las cinco empresas que más aportaron a la marca.',['El premio se entregó en la Convención Mundial de Distribuidores de Hangcha, en China, con cerca de 500 distribuidores de más de 100 países.'],'Inchcape en LinkedIn',LI_('7535797308018352128')),
}
# notas que antes eran lista sin foto (retail, más reconocimientos, sociales, agenda)
def md(sec,f,m,t,d,b,src,u,cred=None,orig='Ver la nota original',sinano=False):
    return dict(sec=sec,fecha=f,marca=m,t=t,d=d,body=[d]+b,src=(src,u),vid=False,cred=cred or 'Foto: '+src,orig=orig,sinano=sinano)
PRU='https://www.peru-retail.com/'
I.update({
'metro':md('Retail','30 dic.','Metro','Metro abre en Piura y llega a 70 locales en el Perú','La cadena de Cencosud sumó una tienda en el centro comercial Plaza del Sol.',['El local está en el primer piso, en la avenida Guillermo Gulman 540, y supera los 2,330 metros cuadrados. Tiene panadería, comidas preparadas y pollos a la brasa.','Con esta apertura, Metro tiene tres locales en Piura y cierra un año con seis inauguraciones.'],'Perú Retail',PRU+'metro-inaugura-nueva-tienda-y-alcanza-los-70-supermercados-en-peru-donde-se-ubica/'),
'wong':md('Retail','24 dic.','Wong','Wong inaugura dos locales en Lima y suma 23','Las nuevas tiendas están en Surco y San Miguel.',['Wong Primavera, en el centro comercial The Square, tiene más de 4,100 metros cuadrados en dos niveles, con Wong Bistró, cava de vinos y pescadería renovada. La otra tienda está en Marina City Center.','Entre las dos suman más de 6,900 metros cuadrados y cerca de 386 puestos de trabajo.'],'Perú Retail',PRU+'wong-suma-dos-nuevos-supermercados-en-lima-y-alcanza-23-tiendas-en-peru-donde-se-ubican/'),
'tambo':md('Retail','23 dic.','Tambo','Tambo llega a las 1,000 tiendas','La cadena de conveniencia alcanzó la cifra tras abrir unos 230 locales en 2026.',['La tienda número mil está en la avenida Alameda Sur, en Los Cedros de Villa, Chorrillos. La marca preparó activaciones entre el 15 y el 19 de diciembre.','Tambo abrió su primer local en Comas en abril de 2015 y llegó a provincias en diciembre de 2022, con Chiclayo.'],'Perú Retail',PRU+'tambo-marca-un-hito-al-alcanzar-las-1-000-tiendas-y-prepara-actividades-en-distintas-ciudades-del-pais/'),
'miniso':md('Retail','16 dic.','Miniso','Miniso abre su tienda 48 en The Square, Surco','El local supera los 300 metros cuadrados y ofrece más de 5,000 productos distintos.',['Está en el segundo nivel del centro comercial, en la avenida Primavera 2221.','La tienda reúne líneas con licencia como Sanrio, Disney, Harry Potter y Star Wars, y estrena la de Avengers.'],'Perú Retail',PRU+'miniso-alcanza-las-48-tiendas-en-peru-con-una-nueva-apertura-donde-esta-ubicada-y-que-ofrece/'),
'ranking':md('Premios','16 dic.','Siemens, Metso, MSA y Orica','Siemens, Metso, MSA y Orica destacan en el Ranking de Proveedores','El ranking de proveedores mineros premió a sus ganadores el 14 de diciembre en el Ministerio de Energía y Minas.',['La consultora Phibrand elaboró el ranking y lo organizó en el Perú junto con el ministerio.','Siemens fue reconocida en instrumentación y sistemas de control; Metso, en chancado y revestimientos para molinos; MSA, en implementos de seguridad personal; y Orica, en explosivos y voladura.'],'Minería y Proyectos','https://mineriayproyectos.com/mineria/2026/12/16/ranking-proveedores-mineria-2026-ganadores/'),
'rescate':md('Premios','2 dic.','Volcan y Coimolache','Volcan y Coimolache ganan la competencia nacional de rescate minero','Sus brigadas se impusieron en minería subterránea y tajo abierto.',['La Brigada N.º 1 de Volcan ganó en subterránea, seguida por Los Quenuales (Alpayana) y OCP Cobriza. En tajo abierto venció Coimolache, de Buenaventura, delante de UNACEM Perú y Zijin La Arena.','Las pruebas fueron el 7 de noviembre en CETEMIN, que organizó la competencia con el Instituto de Seguridad Minera y el Colegio de Ingenieros del Perú.'],'Revista Seguridad Minera','https://revistaseguridadminera.com/eventos/campeones-rescate-minero-2026/'),
'summa':md('Premios','1 dic.','Summa Gold','Summa Gold supera la auditoría para renovar la ISO 14001:2026','Es la primera minera del Perú en recertificarse con la versión actualizada de la norma ambiental.',['La auditoría de tres días se hizo en la unidad El Toro, en Huamachuco, La Libertad. El equipo de SGS recomendó renovar la certificación, cuya emisión final corresponde al organismo certificador.'],'Construnoticias','https://construnoticias.com/2026/12/01/summa-gold-es-la-primera-minera-peruana-en-lograr-la-recertificacion-iso-140012026/'),
'bcd':md('Sociales','15 dic.','BCD','BCD cierra el año con un cóctel para clientes y socios','La empresa reunió a sus invitados en el rooftop del hotel InterContinental de Miraflores.',['Fueron anfitriones Techi Suárez, Country Manager en el Perú; Víctor Gil, director financiero; y Luis Llanos, gerente comercial.','La noche tuvo música en vivo con Hannah y su banda, gastronomía y coctelería.'],'T News','https://tnews.com.pe/bcd-celebra-coctel-con-clientes/'),
'ccl':md('Agenda','28 de enero 2027','Cámara de Comercio de Lima','Conferencia CCL y ESAN: negocios y desafíos económicos 2027','Una mañana para revisar las perspectivas de la economía peruana.',['Es el jueves 28 de enero, de 8:30 a 11:00, en la avenida Giuseppe Garibaldi 396, Jesús María.','La conferencia analiza retos y oportunidades con foco en inversión, competitividad y desarrollo empresarial. La inscripción está en la página del organizador.'],'La Cámara','https://lacamara.pe/eventos/oportunidades-de-negocios-y-desafios-economicos-para-el-2027/','Foto de referencia (Boulevard de Asia): Perú Retail','Ver la página del organizador',True),
'expoisp':md('Agenda','18 y 19 de febrero 2027','Expo ISP Perú','Expo ISP Perú, en el Centro de Convenciones ESAN','El encuentro de proveedores de internet y telecomunicaciones se realiza durante dos días.',['Lo organiza Cable TV+ bajo el lema “Conexiones que transforman”. El sitio del evento ofrece entradas y reserva de stands.'],'sitio oficial de Expo ISP Perú','https://expoispperu.com/','Imagen: Expo ISP Perú','Ver el sitio oficial',True),
'expoprov':md('Agenda','11 al 13 de marzo 2027','Expo Proveedores','Expo Proveedores, en el Centro de Exposiciones Jockey','La feria de proveedores del Estado vuelve durante tres días.',['El ingreso es libre con registro previo en la web del organizador.'],'sitio oficial de Expo Proveedores','https://expoproveedores.pe/','Imagen: Expo Proveedores','Ver el sitio oficial',True),
'fit':md('Agenda','12 al 14 de abril 2027','FIT Perú y el Mundo','FIT Perú y el Mundo, en Miraflores','La feria de turismo reúne a profesionales del sector en tres jornadas.',['El lunes 12 es el cóctel de inauguración, el martes 13 la rueda de negocios y el miércoles 14 la feria para profesionales.'],'sitio oficial de FIT Perú','https://fitperuyelmundo.com/','Foto de referencia (Boulevard de Asia): Perú Retail','Ver el sitio oficial',True),
})
# --- barrido 1 ene 2027 ---
def nv(sec,f,m,t,d,b,src,u,vid=False):
    x=it(f,m,t,d,b,src,u,vid); x['sec']=sec; return x
LP='https://lnkd.in/p/'
I.update({
'antbodega':nv('Eventos','30 dic. 2026','Antamina','Inauguran bodega para los vitivinicultores del valle de Culebras','La asociación de productores de Huarmey estrenó un local de 150 m² para elaborar vinos y destilados.',['La Asociación de Agricultores del Valle de Culebras – Cadena Productiva de la Vid inauguró la bodega multipropósito, equipada con tecnología especializada para procesar uvas.','La obra fue posible por el cofinanciamiento de PROCOMPITE 2026 de la Municipalidad Provincial de Huarmey, el aporte de los vitivinicultores y la participación de Antamina en el expediente técnico y en los materiales para el techado.','La infraestructura dará servicios a otros productores del valle y se complementa con siete hectáreas de uvas viníferas y de doble propósito.'],'Antamina en LinkedIn',LP+'eDWXRS5V'),
'plazavea':nv('Eventos','29 dic. 2026','plazaVea y Vivanda','plazaVea y Vivanda forman a sus mentores con Train The Trainers','En cuatro sesiones, los mentores reforzaron liderazgo, comunicación y acompañamiento.',['El programa trabajó habilidades de liderazgo, comunicación, retroalimentación y acompañamiento.','Los participantes conocieron herramientas para dar comentarios oportunos, delegar según las capacidades de cada persona en formación y ayudarla a ganar confianza y autonomía.','Para la empresa, ser mentor va más allá de enseñar y supervisar: también es escuchar, guiar y ayudar a otros a descubrir su potencial.'],'plazaVea y Vivanda en LinkedIn',LP+'egkEs5Cn'),
'antproinv':nv('Premios','29 dic. 2026','Antamina','ProInversión distingue a Antamina por Obras por Impuestos en Áncash','El reconocimiento responde a dos hitos: un hospital en Huarmey y el mantenimiento de una carretera.',['Los hitos son la entrega del Nuevo Hospital de Huarmey y la adjudicación del mantenimiento de la carretera AN-110 Cátac–Chavín de Huántar–San Marcos–Succha.','Claudia Cooper, vicepresidenta de Sostenibilidad y Asuntos Externos de Antamina, destacó el trabajo conjunto con las autoridades para que las obras públicas presten el servicio previsto.'],'Antamina en LinkedIn',LP+'e97rrD2n',True),
'claro':nv('Eventos','23 dic. 2026','Claro','Claro celebra a quienes cumplen 10, 15 y 20 años en la empresa','Una ceremonia reconoció la trayectoria de colaboradores de todo el Perú.',['Encabezaron la ceremonia Harold Lynett, director de Recursos Humanos; Alejandro Ballon, director de la Región Norte; y Fredy Hawie, director de la Región Sur, junto a otros líderes de la compañía.','En el encuentro, los líderes agradecieron personalmente a los homenajeados por su compromiso y por lo que han aportado a la historia de la empresa.'],'Claro Perú en LinkedIn',LP+'e_wTGyC8'),
'mbmunay':nv('Campañas','23 dic. 2026','Mibanco','NaviDAR Munay: voluntarios de Mibanco llegan a más de 500 niños','Más de 200 voluntarios apadrinaron niños, prepararon regalos y compartieron una jornada navideña.',['La jornada es parte de NaviDAR Munay, la iniciativa navideña de voluntariado del banco.','Además, los voluntarios llevaron mensajes de prevención frente al Fenómeno El Niño.'],'Mibanco en LinkedIn',LP+'eBag-fZi',True),
'saasaag':nv('Campañas','22 dic. 2026','SAASA','SAASA y AGUNSA se asocian para operar carga aérea en Santiago','SAASA adquirió el 50% del negocio en el aeropuerto Arturo Merino Benítez.',['SAASA Chile, subsidiaria de Andino Global, y AGUNSA Cargo Terminal operarán en conjunto la terminal bajo el nombre Agunsa Saasa Terminal de Carga SpA.','Enrique Vargas Loret de Mola, gerente general de SAASA, señaló que «Chile es un mercado relevante para continuar desarrollando nuestras capacidades en el negocio de carga aérea».','SAASA aporta su experiencia aeroportuaria, como servicios de rampa y manejo de cadenas de frío, y AGUNSA su conocimiento del mercado chileno y de la logística local.'],'SAASA en LinkedIn',LP+'e3hfCXvA'),
'rimacplat':nv('Campañas','22 dic. 2026','Rimac','Rimac lanza una plataforma sobre el Fenómeno El Niño','Reúne datos de su Centro de Monitoreo, consejos de prevención y orientación sobre coberturas.',['La plataforma busca acompañar a personas y empresas antes, durante y después de una emergencia.','Incluye además los canales de atención de la aseguradora.'],'Rimac en LinkedIn',LP+'ePzhi9rQ',True),
'academy':nv('Eventos','22 dic. 2026','Rimac','RIMAC Academy capacita a corredores en Riesgos Generales','Especialistas de Suscripción y Siniestros compartieron herramientas para la gestión comercial.',['RIMAC Academy es el programa de capacitación que forma parte de RIMAC Brokers+.','La aseguradora señala que busca fortalecer el vínculo con sus corredores y apoyar su desarrollo.'],'Rimac en LinkedIn',LP+'e43-YTEC'),
'mbgamarra':nv('Eventos','21 dic. 2026','Mibanco','Mibanco lleva la celebración navideña a Gamarra','El banco compartió una noche especial con emprendedores, familias y vecinos.',['La entidad destacó a la comunidad de Gamarra como un lugar lleno de esfuerzo y sueños.','Mibanco afirma que seguirá acompañando a quienes nunca dejan de salir adelante.'],'Mibanco en LinkedIn',LP+'eg5rYqbc',True),
'mktnight':nv('Eventos','18 dic. 2026','Backus','Pilsen Cero acompaña el Marketing Night 2026','La comunidad de marketing se reunió para conectar de cara a 2027.',['Backus se sumó al encuentro con experiencias para compartir y brindar, con Pilsen Cero como protagonista.','La empresa describió la noche como una ocasión para crear conexiones y abrir oportunidades.'],'Backus en LinkedIn',LP+'eKsdx2w2'),
'bbva75':nv('Eventos','18 dic. 2026','BBVA','BBVA festeja sus 75 años en el Perú con su equipo','Una noche de música para celebrar el aniversario y los logros de 2026.',['El banco reunió a sus colaboradores para celebrar, «como un solo equipo», sus 75 años de historia en el país.','La entidad agradeció a su gente por el talento y el compromiso que le permiten seguir avanzando.'],'BBVA en Perú en LinkedIn',LP+'ekejksHW',True),
'pacdes':nv('Eventos','18 dic. 2026','Pacífico Seguros','Pacífico comparte un desayuno navideño con sus corredores','Un reencuentro para repasar los logros de 2026 y agradecer la confianza.',['Participaron Miguel Ortiz de Zevallos Gonzáles Vigil, Miguel Fernández Arbulú y Jimena Becerra.','La aseguradora agradeció también a su equipo comercial, liderado por Italo Correa, Romina Delgado Chiappe, Carina Pestana e Igor Ortiz de Zevallos Montañez.'],'Pacífico Seguros en LinkedIn',LP+'emA_bw5E',True),
'saasaox':nv('Eventos','18 dic. 2026','SAASA','SAASA recibe a alumnos de Oxford y de Pacífico Business School','Estudiantes del EMBA de Saïd Business School conocieron la operación aeroportuaria.',['La jornada fue de acercamiento e intercambio de experiencias, con representantes de Pacífico Business School.','SAASA presentó sus operaciones y compartió los retos de gestión de su industria.'],'SAASA en LinkedIn',LP+'emq5im7J'),
'guia':nv('Eventos','18 dic. 2026','Backus','Presentan la guía «Dónde comer en Lima y más regiones del Perú»','La publicación se basa en los Premios Somos 2026, con El Comercio y Grupo Planeta.',['Backus señaló que fue parte del lanzamiento de esta primera edición.','La guía invita a descubrir la cocina peruana y a los talentos que la llevan a otro nivel.'],'Backus en LinkedIn',LP+'ec_cmryr',True),
'precio':nv('Premios','17 dic. 2026','Backus','Backus premia a más de 100 ganadores de «El Precio que Premia»','El programa reconoce a los aliados que trasladan el precio sugerido.',['Los ganadores, de todo el país, fueron reconocidos junto a aliados como BEES.','La empresa indicó que seguirá impulsando el proyecto para premiar a más aliados.'],'Backus en LinkedIn',LP+'ecNAdWwg'),
'belcorp':nv('Eventos','11 dic. 2026','Belcorp','Belcorp reúne a emprendedoras en su quinto Open Mic','Egresadas de dos programas de Fundación Belcorp compartieron experiencias sobre emprender.',['Participaron egresadas de Mujeres Sin Límites y de Aceleradora.','Estefany Trejo, de Crafters, contó su trayectoria como emprendedora.','Las participantes destacaron la importancia de seguir capacitándose en herramientas financieras y digitales, conocer a los clientes y construir redes de apoyo.'],'Belcorp en LinkedIn',LP+'ePfbK7_J'),
'indrive':md('Campañas','16 dic. 2026','inDrive','inDrive instala un árbol de 15 metros y un panel de verano','Dos intervenciones de gran formato en el parque Kennedy y la Panamericana Sur.',['La campaña se llama «Temporada inDrive». El árbol navideño está en el parque Kennedy, en Miraflores, y muestra los servicios de la aplicación.','El panel de bienvenida al verano 2027 está en el kilómetro 38.5 de la Panamericana Sur, en Punta Hermosa, y refuerza la idea de una tarifa acordada entre pasajero y conductor.'],'Mercado Negro','https://www.mercadonegro.pe/publicidad/branding/indrive-kennedy-navidad-verano/'),
})
OGN={'rimacverano':'rimacverano-v2'}
for k,x in I.items():
    im=Image.open(f'{ROOT}/img/p/{k}.jpg').convert('RGB'); im.save(f'{OUT}/img/{k}.jpg',quality=82,optimize=True); DIM[k]=im.size
    w,h=im.size; r=1200/630
    if w/h>r: nw=int(h*r); c=im.crop(((w-nw)//2,0,(w+nw)//2,h))
    else: nh=int(w/r); t=int((h-nh)*.4); c=im.crop((0,t,w,t+nh))
    c.resize((1200,630),Image.LANCZOS).save(f'{OUT}/og/{OGN.get(k,k)}.jpg',quality=85)
    red=x['src'][0].split(' en ')
    x.update(f=k+'.html',img=k,cred=x.get('cred') or ('Imagen del video publicado por ' if x['vid'] else 'Foto: ')+red[0]+(', en ' if x['vid'] else ', publicación en ')+red[-1])
EVENTOS=['antamina','inchcape','paccierre','backus','ibkawards','hoc','design','pdk','lealtad','hocferia','kfc','influencer','starbucks']
for k in EVENTOS: I[k]['sec']='Eventos'
for k in ['pacaniquem','pacsur','rimacverano','ibknavidad']: I[k]['sec']='Campañas'
I['hangcha']['sec']='Premios'
M={x['img']:x for x in N}
for x in N:
    x['marca']={'loreal':"L'Oréal",'havaianas':'Havaianas','siderperu':'SIDERPERU','bbva':'BBVA'}[x['img']]
    x['fecha']=''; x['sec']='Premios' if x['sec']=='Premios' else 'Campañas'; x['vid']=False
# ---- fechas, orden y archivo por mes ----
MESES='enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
ABR='ene feb mar abr may jun jul ago sep oct nov dic'.split()
AF=ROOT+'/webgen/altas.json'; ALTAS=json.load(open(AF))  # fecha en que cada nota salió en la web
SIN_ANO=set(ALTAS)  # notas de 2026 escritas sin año
AGF={'ccl':('2027-01-28','2027-01-28'),'expoisp':('2027-02-18','2027-02-19'),'expoprov':('2027-03-11','2027-03-13'),'fit':('2027-04-12','2027-04-14')}
for k,x in I.items():
    if x['sec']=='Agenda': x['iso'],x['fin']=AGF[k]; x['year']=x['iso'][:4]; continue
    m=re.fullmatch(r'(\d+) (\w{3})\.(?: (20\d\d))?',x['fecha']); y=m[3] or ('2026' if x['f'] in SIN_ANO else None)
    assert y, f'Falta el año en la fecha de {k}'
    x['fecha']=f'{m[1]} {m[2]}.'; x['year']=y; x['iso']=f'{y}-{ABR.index(m[2])+1:02d}-{int(m[1]):02d}'
for k,d in {'loreal':'2026-12-01','havaianas':'2026-12-01','bbva':'2026-12-23','siderperu':'2026-11-18'}.items(): M[k]['iso']=d; M[k]['year']=d[:4]
ALL=list(I.values())+N
for x in ALL: ALTAS.setdefault(x['f'],TODAY)
json.dump(ALTAS,open(AF,'w'),indent=1,sort_keys=True)
def de(*secs): return sorted([x for x in ALL if x['sec'] in secs],key=lambda x:x['iso'],reverse=True)
def variado(xs,n):
    out,ya=[],set()
    for x in xs:
        b=x['marca'].split(' ·')[0]
        if b not in ya: out.append(x); ya.add(b)
    return out[:n]
MAX=12
EVT=de('Eventos'); CAMP=de('Campañas'); PRM=de('Premios'); RET=de('Retail'); SOC=de('Sociales')
PORTADA=sorted([I[k] for k in ['antbodega','inchcape','paccierre','plazavea','claro','mbgamarra','bbva75','belcorp']],key=lambda x:x['iso'],reverse=True)
PROX=sorted([x for x in de('Agenda') if x['fin']>=TODAY],key=lambda x:x['iso']); PASADOS=[x for x in de('Agenda') if x['fin']<TODAY]
def anteriores(slug,nombre,sec,xs):
    meses={}
    for x in xs: meses.setdefault(x['iso'][:7],[]).append(x)
    if not meses: return ''
    anos={}
    for ym in sorted(meses):
        f=f'{slug}-{ym}.html'; mes=MESES[int(ym[5:])-1]
        page(f,f'{nombre}: {mes} {ym[:4]}',f'{nombre} de {mes} de {ym[:4]} en Trendtanks.',head(f'{nombre}: {mes} {ym[:4]}',f'<a href="{slug}.html" style="text-decoration:underline">Volver a lo más reciente</a>')+grid([card(x) for x in meses[ym]]),sec)
        anos.setdefault(ym[:4],[]).append(f'<a href="{f}" style="display:inline-block;padding:10px 16px;border:1px solid {K};margin:0 8px 8px 0;font-weight:600">{mes.capitalize()}</a>')
    out='<h2>Anteriores</h2>'
    for i,a in enumerate(sorted(anos,reverse=True)):
        fila=''.join(anos[a])
        out+=f'<h3>{a}</h3><div>{fila}</div>' if i<2 else f'<details><summary style="cursor:pointer;font-size:21px;font-weight:600;padding:8px 0">{a}</summary>{fila}</details>'
    return out

def meta(x): return e(x['marca'])+(f' · {x["fecha"]}'+('' if x.get('sinano') else ' '+x['year']) if x['fecha'] else '')
def card(x): return f'<article class="c"><a href="{x["f"]}">{img(x["img"],x["t"],"card")}<div class="meta">{meta(x)}</div><h3>{e(x["t"])}</h3></a><p class="p">{e(x["d"])}</p><a class="more" href="{x["f"]}">Ver más</a></article>'
def mini(x): return f'<article class="mini"><a href="{x["f"]}">{img(x["img"],x["t"],"th")}</a><div><div class="meta">{meta(x)}</div><h3><a href="{x["f"]}">{e(x["t"])}</a></h3></div></article>'
def lead(x): return f'<article class="c"><a href="{x["f"]}">{img(x["img"],x["t"],"hero",True)}<div class="meta">{meta(x)}</div><h3 class="big">{e(x["t"])}</h3></a><p class="p">{e(x["d"])}</p><a class="more" href="{x["f"]}">Ver más</a></article>'
def grid(x): return '<div class="grid">'+''.join(x)+'</div>'
def block(xs,extra=''): return f'<div class="row"><div class="main">{lead(xs[0])}</div><div class="side">{"".join(mini(x) for x in xs[1:4])}{extra}</div></div>'+(f'<div style="height:34px"></div>{grid([card(x) for x in xs[4:]])}' if xs[4:] else '')
def head(h1,dek): return f'<div style="padding:26px 0 8px"><h1>{h1}</h1><p class="dek">{dek}</p></div>'

for x in ALL:
    para=''.join(f'<p>{e(p)}</p>' for p in x['body'])
    more=[y for y in de(x['sec']) if y is not x][:3]
    if x['img'] in I:
        w,h=DIM[x['img']]
        pic=img(x['img'],x['t'],'art' if h<=w else 'art tall',True)
        origen=f'<p><a class="cta" href="{x["src"][1]}" target="_blank" rel="noopener">'+(x.get('orig') or 'Ver publicación original'+(' y video' if x['vid'] else ''))+f'</a></p><div class="meta">Fuente: {e(x["src"][0])}</div>'
        cred=x['cred']
    else:
        pic=img(x['img'],x['t'],'hero',True); origen=f'<div class="meta">Fuente: <a href="{x["src"][1]}">{x["src"][0]}</a></div>'; cred=x['cred']
    body=f'<div style="padding:26px 0 20px"><div class="sec">{meta(x)}</div><h1>{e(x["t"])}</h1><p class="dek">{e(x["d"])}</p></div><div class="row"><article class="main">{pic}<div class="meta">{e(cred)}</div><div class="body">{"".join(f"<p>{e(p)}</p>" for p in (x["body"][1:] if x["img"] in I else x["body"]))}</div>{origen}'+(f'<h2>Videos</h2>{vids(x["vids"])}' if x.get('vids') else '')+f'</article>{side()}</div>'+(f'<h2>Más de {x["sec"].lower()}</h2>{grid([card(y) for y in more])}' if more else '')
    page(x['f'],x['t'],x['d'],body,x['sec'],OGN.get(x['img'],x['img']),[{"@type":"NewsArticle","headline":x['t'],"description":x['d'],"image":[f"{SITE}/og/{OGN.get(x['img'],x['img'])}.jpg"],"datePublished":ALTAS[x['f']]+"T12:00:00-05:00","dateModified":ALTAS[x['f']]+"T12:00:00-05:00","author":{"@id":SITE+"/#org"},"publisher":{"@id":SITE+"/#org"},"mainEntityOfPage":url(x['f']),"articleSection":x['sec'],"inLanguage":"es-PE","isBasedOn":x['src'][1]}],'article')

home='<h2 style="margin-top:28px">Eventos</h2>'+block(PORTADA)+'<p><a class="cta" href="eventos.html">Ver todos los eventos</a></p>'
home+='<h2>Campañas y marketing</h2>'+block(variado(CAMP,7),side().replace('<aside class="side">','').replace('</aside>',''))
home+='<h2>Premios y reconocimientos</h2>'+grid([card(x) for x in variado(PRM,8)])+(f'<h2>Agenda</h2>{grid([card(x) for x in PROX[:4]])}' if PROX else '')+BAND
page('index.html','Trendtanks: eventos, campañas y marketing de empresas en Perú','Eventos, campañas de marketing, activaciones, lanzamientos y premios de las empresas en Perú y la región.',home,'Inicio','default')
page('eventos.html','Eventos y activaciones de empresas en Perú','Eventos empresariales y activaciones de marca en Lima y el Perú.',head('Eventos','Encuentros, celebraciones y ceremonias, de lo más nuevo a lo más antiguo.')+grid([card(x) for x in EVT[:MAX]])+f'<h2>Sociales</h2>{grid([card(x) for x in SOC[:MAX]])}'+anteriores('eventos','Eventos','Eventos',de('Eventos','Sociales'))+BAND,'Eventos','default')
page('campanas.html','Campañas de marketing y de verano 2027 en Perú','Campañas de marketing, activaciones de verano 2027 y lanzamientos de marcas en el Perú.',head('Campañas y marketing','Campañas, activaciones y lanzamientos de las marcas en el Perú.')+grid([card(x) for x in CAMP[:MAX]])+anteriores('campanas','Campañas','Campañas',CAMP)+f'<h2>Videos</h2>{vids(["tk1","tk2","tk3"])}'+BAND,'Campañas','havaianas')
page('premios.html','Premios y reconocimientos a empresas en Perú','Premios, rankings y certificaciones de empresas peruanas.',head('Premios y reconocimientos','Las empresas que fueron distinguidas.')+grid([card(x) for x in PRM[:MAX]])+anteriores('premios','Premios','Premios',PRM)+BAND,'Premios','siderperu')
page('retail.html','Aperturas y noticias de retail en Perú','Nuevas tiendas y aperturas de supermercados y cadenas en el Perú.',head('Retail y aperturas','Tiendas que abren y cadenas que crecen.')+grid([card(x) for x in RET[:MAX]])+anteriores('retail','Retail','Retail',RET)+BAND,'Retail')
evs=[("2027-01-28",None,AG[0][1],"Av. Giuseppe Garibaldi 396, Jesús María"),("2027-02-18","2027-02-19","Expo ISP Perú","Centro de Convenciones ESAN"),("2027-03-11","2027-03-13","Expo Proveedores","Centro de Exposiciones Jockey"),("2027-04-12","2027-04-14","FIT Perú y el Mundo","Miraflores")]
ld=[dict({"@type":"Event","name":n,"startDate":s,"location":{"@type":"Place","name":p,"address":{"@type":"PostalAddress","addressLocality":"Lima","addressCountry":"PE"}}},**({"endDate":f_} if f_ else {})) for s,f_,n,p in evs if p and (f_ or s)>=TODAY]
page('agenda.html','Agenda de eventos empresariales en Lima 2027','Conferencias, ferias y exposiciones de negocios en Lima, con fecha, lugar y fuente.',head('Agenda de eventos empresariales en Lima 2027','Conferencias y ferias de negocios. Confirma fechas con el organizador antes de ir.')+grid([card(x) for x in PROX])+anteriores('agenda','Agenda','Agenda',PASADOS)+BAND,'Agenda','default',ld)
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
# Nosotros, privacidad y buscador
def sec2(h,*ps): return (f'<h2>{h}</h2>' if h else '')+''.join(f'<p class="dek" style="max-width:720px;margin:0 0 18px">{p}</p>' for p in ps)
page('nosotros.html','Nosotros','Por qué existe Trendtanks: dejar registro de las personas y los esfuerzos que hay detrás de cada empresa.',head('Nosotros','Detrás de cada empresa hay personas que impulsan proyectos, equipos que celebran sus logros, voluntarios que dedican su tiempo a una causa y emprendedores que hacen realidad sus ideas.')+sec2('','Son historias y esfuerzos que merecen ser contados y quedar registrados.','Trendtanks es un magazine en línea que reúne eventos corporativos, campañas, premios y aperturas de medianas y grandes empresas del Perú y de la región.','Buscamos acercar esas historias a más personas y contribuir a construir una memoria de la actividad empresarial.'))
page('privacidad.html','Privacidad','Cómo mide Trendtanks las visitas y qué pasa con la información que nos envías.',head('Privacidad','Qué medimos y qué hacemos con lo que nos envías.')+sec2('Cookies y medición','Utilizamos Google Analytics, que emplea cookies para medir las visitas a nuestra web y los clics en publicidad y en los enlaces a WhatsApp. La medición comienza al entrar en la web. Si seleccionas la opción «No medirme», dejamos de registrar tu actividad en ese navegador.')+sec2('Envío de información','El formulario de envío de eventos no almacena datos en nuestra web. La información que ingresas se traslada a WhatsApp, donde tú decides si deseas enviarla.','Utilizamos la información que nos proporcionas únicamente para verificar y publicar la nota.')+sec2('Corrección y retiro de información',f'Si deseas solicitar la corrección o el retiro de información publicada, puedes contactarnos por WhatsApp al <a href="{WA}">+51 959 261 300</a>.'))
IDX=json.dumps([[x['t'],x['d'],x['marca'],x['f'],x['iso'],x['fecha']+' '+x['year'] if x['sec']!='Agenda' else x['fecha'],' '.join(x.get('body',[]))] for x in sorted(ALL,key=lambda x:x['iso'],reverse=True) if x.get('marca') is not None],ensure_ascii=False).replace('<','\\u003c')
BJS="""<script>
(function(){
var D=__IDX__,q=document.getElementById('q'),r=document.getElementById('res'),c=document.getElementById('cuenta');
function n(s){return s.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase()}
function ver(){var w=n(q.value).split(/\\s+/).filter(Boolean);r.textContent='';if(!w.length){c.textContent='';return}
var m=D.filter(function(x){var t=n(x[0]+' '+x[1]+' '+x[2]+' '+x[6]).replace(/navide/g,'navidad navide');return w.every(function(p){return t.indexOf(p)>-1})});
c.textContent=m.length?m.length+(m.length===1?' resultado':' resultados'):'No encontramos notas con esas palabras.';
m.slice(0,30).forEach(function(x){var a=document.createElement('a');a.href=x[3];a.style.cssText='display:block;padding:14px 0;border-bottom:1px solid #ddd';
var s=document.createElement('small');s.textContent=x[2]+' · '+x[5];var h=document.createElement('h3');h.textContent=x[0];var p=document.createElement('p');p.textContent=x[1];a.append(s,h,p);r.append(a)})}
q.addEventListener('input',ver);q.value=new URLSearchParams(location.search).get('q')||'';ver();q.focus();
})();
</script>""".replace('__IDX__',IDX)
page('buscar.html','Buscar en Trendtanks','Busca notas por empresa o palabra.',head('Buscar','Escribe una empresa o una palabra.')+'<div style="max-width:720px;min-height:300px"><input id="q" type="search" aria-label="Buscar" placeholder="Por ejemplo: Rimac o Navidad" style="width:100%;box-sizing:border-box;font:inherit;font-size:20px;padding:14px;border:1px solid #171717"><p id="cuenta" aria-live="polite"></p><div id="res"></div></div>'+BJS)
pub=[p for p in PAGES if p!='404.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{url(p)}</loc><lastmod>{ALTAS.get(p,TODAY)}</lastmod></url>\n' for p in pub)+'</urlset>\n')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
open(OUT+'/feed.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>Trendtanks</title><link>'+SITE+'/</link><description>Eventos, campañas y marketing de empresas en Perú</description><language>es-PE</language>'+''.join(f'<item><title>{e(x["t"])}</title><link>{url(x["f"])}</link><guid>{url(x["f"])}</guid><description>{e(x["d"])}</description><pubDate>{__import__("email.utils").utils.format_datetime(__import__("datetime").datetime.fromisoformat(ALTAS[x["f"]]+"T12:00:00-05:00"))}</pubDate></item>' for x in ALL)+'</channel></rss>\n')
