import asyncio,glob,os,re,json,base64
from playwright.async_api import async_playwright
OUT='/home/claude/tt/web'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch()
        pg=await b.new_page(viewport={'width':1200,'height':630})
        lg=base64.b64encode(open(OUT+'/logo.svg','rb').read()).decode()
        await pg.set_content(f'<body style="margin:0;width:1200px;height:630px;background:#fff;display:flex;align-items:center;justify-content:center;border-bottom:40px solid #ff4b24;box-sizing:border-box"><img src="data:image/svg+xml;base64,{lg}" style="width:900px">')
        await pg.screenshot(path=OUT+'/og/default.jpg',type='jpeg',quality=90)
        bad=[]
        for w,h in((390,844),(1280,900)):
            pg=await b.new_page(viewport={'width':w,'height':h})
            for f in sorted(glob.glob(OUT+'/*.html')):
                await pg.goto('file://'+f); await pg.wait_for_timeout(300)
                sw=await pg.evaluate('document.documentElement.scrollWidth')
                if sw>w: bad.append((os.path.basename(f),w,sw))
                n=os.path.basename(f)[:-5]
                if n in('index','loreal-beauty-boulevard-asia-verano-2027','agenda','cobertura'):
                    await pg.evaluate('document.querySelectorAll("img").forEach(i=>i.loading="eager")'); await pg.wait_for_timeout(300)
                    await pg.screenshot(path=f'/tmp/r/w_{n[:6]}_{w}.png',full_page=True)
        await b.close()
    miss=[]
    for f in glob.glob(OUT+'/*.html'):
        s=open(f).read()
        for u in re.findall(r'(?:href|src)="([^"]+)"',s):
            if not u.startswith(('http','#','data:')) and not os.path.exists(OUT+'/'+u): miss.append((f,u))
        for u in re.findall(r'content="https://trendtanks.com/(og/[^"]+)"',s):
            if not os.path.exists(OUT+'/'+u): miss.append((f,u))
        json.loads(re.search(r'ld\+json">(.*?)</script>',s,re.S).group(1))
    print('desborde',bad,'faltan',miss,'paginas',len(glob.glob(OUT+'/*.html')))
asyncio.run(main())
