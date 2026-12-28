"""Versão STORY (1080x1920) de cada slide dos carrosséis da semana, com layout próprio para 9:16.
Regra do Leonardo em 16/12/2026: todo post replicado no story sai em 2 tamanhos; nunca usar a arte do feed (1080x1350) no story.
Conteúdo dentro da área segura (y 250 a 1580), longe do topo e da barra de resposta do Instagram.
Uso: python3 ferramentas/semana_2812/stories_carrossel.py  -> posts/<data>/foni_story_0830_carrossel_NN.jpg
"""
import os, re, sys, asyncio, importlib.util
AQ = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("semana2812", os.path.join(AQ, "gerar.py"))
sm = importlib.util.module_from_spec(spec); spec.loader.exec_module(sm)

CSS = """<style>h1{font-size:96px!important}.bd,.cta{text-wrap:balance}.bd{font-size:42px!important;max-width:888px!important}
.note{font-size:34px!important;color:#8E8E93!important;max-width:888px!important}.eb.g{font-size:34px!important}
.rows div{font-size:40px!important;padding:30px 0!important}.cta{font-size:42px!important;line-height:1.35}
.cmp{margin-top:80px!important}.cmp div{padding:46px 0!important}.cmp span{font-size:34px!important}.cmp b{font-size:58px!important}
.count{color:#8E8E93!important}</style></head>"""

MEDE = """() => {const r=[]; const w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT); let n;
 while(n=w.nextNode()){if(!n.textContent.trim()||n.parentElement.tagName=='STYLE')continue; const g=document.createRange(); g.selectNodeContents(n); r.push(...g.getClientRects());}
 document.querySelectorAll('img').forEach(i=>r.push(i.getBoundingClientRect()));
 return [Math.min(...r.map(x=>x.left)),Math.min(...r.map(x=>x.top)),Math.max(...r.map(x=>x.right)),Math.max(...r.map(x=>x.bottom))].map(Math.round)}"""


def monta(inner, kind, i, n):
    html = sm.page(inner, "story", pg=f"{i:02d}/{n:02d}", kind=kind).replace("</head>", CSS, 1)
    if 'class="fotos"' in inner:
        html = re.sub(r'<div class="blk" style="[^"]*">', '<div class="blk" style="top:400px">', html, count=1)
        html = html.replace("bottom:70px;display:flex;justify-content:center;gap:140px", "top:880px;display:flex;justify-content:center;gap:60px").replace("bottom:70px;display:flex;justify-content:center;gap:90px", "top:880px;display:flex;justify-content:center;gap:60px")
        html = html.replace("height:540px", "height:560px").replace("height:380px", "height:420px")
        html = html.replace("font-size:42px;font-weight:600", "font-size:48px;font-weight:600").replace("font-size:31px", "font-size:34px")
    return html


async def main():
    async with sm.async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for d, base, slides in sm.CARROSSEIS:
            for i, (inner, kind) in enumerate(slides, 1):
                await pg.set_content(monta(inner, kind, i, len(slides)), wait_until="load")
                await pg.evaluate("document.fonts.ready")
                if 'class="fotos"' in inner:
                    await pg.evaluate("() => document.querySelectorAll('svg.glow').forEach(x => x.remove())"); r = "ok"
                else:
                    r = await pg.evaluate(sm.LINHA_JS, 1920)
                x0, y0, x1, y1 = c = await pg.evaluate(MEDE)
                assert x0 >= 30 and x1 <= 1050 and y0 >= 250 and y1 <= 1580, (d, i, "fora da área segura", c)
                await pg.screenshot(path=os.path.join(sm.ROOT, "posts", d, f"foni_story_0830_carrossel_{i:02d}.jpg"), type="jpeg", quality=95)
                print(d, i, "linha", r, "conteúdo", c)
        await b.close()

asyncio.run(main())
