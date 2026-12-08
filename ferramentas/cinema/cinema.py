"""Motor de Reels cinematográficos da Foni BR (07/12/2026).
Cada Reel é uma página HTML com uma função render(t) determinística; o Playwright tira um quadro por vez
(30 fps) e o ffmpeg monta o MP4. Linguagem: texto entrando palavra a palavra com desfoque, câmera em
movimento lento (push-in), revelação de produto saindo do escuro, varredura de luz entre cenas, linha verde
desenhando-se no fechamento, vinheta. Sem emojis. Preço só aparece dentro das artes oficiais (cena "anuncio").
"""
import os, base64, asyncio, subprocess, shutil, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOGO = "data:image/png;base64," + base64.b64encode(open(os.path.join(ROOT, "marca", "logo_transparente.png"), "rb").read()).decode()
FPS = 30


def uri(path):
    ext = "png" if path.lower().endswith("png") else "jpeg"
    return f"data:image/{ext};base64," + base64.b64encode(open(path, "rb").read()).decode()


def palavras(txt, cls=""):
    """'Seu iPhone|vira relógio' -> linhas (|) com palavras animáveis; *texto* sai em cinza."""
    out, dim = [], False
    for linha in txt.split("|"):
        ws = []
        for w in linha.split(" "):
            if w.startswith("*"):
                dim = True
            c = "w dim" if dim else "w"
            if w.endswith("*"):
                dim = False
            ws.append(f'<span class="m"><span class="{c}">{w.strip("*")}</span></span>')
        out.append(f'<div class="ln {cls}">{" ".join(ws)}</div>')
    return "".join(out)


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;background:#000;overflow:hidden;font-family:'Inter',sans-serif;color:#F5F5F7;-webkit-font-smoothing:antialiased}
.cena{position:absolute;inset:0;opacity:0;will-change:transform,opacity}
.m{display:inline-block;overflow:hidden;vertical-align:bottom;padding:0 0 .08em}
.w{display:inline-block}
.dim{color:#8E8E93}
.ln{font-size:96px;font-weight:700;letter-spacing:-3px;line-height:1.08}
.ln.med{font-size:72px;letter-spacing:-2px}
.ln.peq{font-size:44px;font-weight:500;letter-spacing:-.5px;line-height:1.3;color:#A1A1A6}
.ln.cta{color:#30D158;font-weight:600}
.tag{font-size:30px;font-weight:600;letter-spacing:8px;color:#30D158}
.txt{position:absolute;left:96px;right:96px}
.logo{position:absolute;left:0;right:0;text-align:center}
.vinheta{position:absolute;inset:0;pointer-events:none;background:radial-gradient(ellipse at 50% 45%,transparent 55%,rgba(0,0,0,.65) 100%);z-index:50}
.varre{position:absolute;inset:-20%;pointer-events:none;z-index:40;opacity:0;
 background:linear-gradient(105deg,transparent 40%,rgba(92,255,154,.10) 47%,rgba(255,255,255,.35) 50%,rgba(92,255,154,.10) 53%,transparent 60%)}
.t-anuncio img{position:absolute;inset:0;width:1080px;height:1920px}
.fone{position:absolute;left:50%;top:860px;width:920px;height:440px;margin-left:-460px;border-radius:78px;
 background:#050505;box-shadow:0 0 0 10px #1c1c1e,0 0 0 12px #3a3a3c,0 40px 120px rgba(0,0,0,.8)}
.tela{position:absolute;inset:18px;border-radius:60px;overflow:hidden;background:#000}
.cabo{position:absolute;left:100%;top:50%;width:400px;height:14px;margin-top:-7px;margin-left:12px;border-radius:7px;background:linear-gradient(90deg,#d8d8dc,#9a9aa0)}
.rel{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-weight:200;font-size:250px;letter-spacing:-6px}
.wid{position:absolute;inset:0;display:flex;gap:26px;padding:34px}
.card{flex:1;border-radius:40px;background:#1c1c1e;padding:34px 40px}
.card b{display:block;font-size:34px;font-weight:600;color:#FF453A;letter-spacing:2px}
.card i{display:block;font-style:normal;font-size:150px;font-weight:300;letter-spacing:-4px;line-height:1.05}
.card s{display:block;text-decoration:none;font-size:30px;color:#8E8E93}
.ajustes{position:absolute;left:96px;right:96px;top:860px;border-radius:44px;background:#1c1c1e;padding:44px 52px;font-size:56px;font-weight:500}
.ajustes .cur{display:inline-block;width:5px;height:64px;background:#30D158;vertical-align:middle;margin-left:6px}
"""

JS = r"""
const C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const P=(t,a,b)=>C((t-a)/(b-a));
const E=x=>1-Math.pow(1-x,3);            // easeOutCubic
const EI=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;  // easeInOutCubic
function palavras(el,t,t0,passo=0.07,dur=0.55){
  el.querySelectorAll('.w').forEach((w,i)=>{const p=E(P(t,t0+i*passo,t0+i*passo+dur));
    w.style.transform=`translateY(${(1-p)*105}%)`;w.style.opacity=p;w.style.filter=`blur(${(1-p)*10}px)`;});
}
function linha(path,t,t0,dur){const L=path.getTotalLength();path.style.strokeDasharray=L;path.style.strokeDashoffset=L*(1-E(P(t,t0,t0+dur)));}
function render(t){
  const varre=document.querySelector('.varre'); let vop=0, vx=0;
  CENAS.forEach((c,i)=>{
    const el=document.getElementById('c'+i); const a=c.a,b=c.b,X=0.35;
    const op=Math.min(P(t,a-X/2,a+X/2), 1-P(t,b-X/2,b+X/2)); el.style.opacity=C(op);
    if(t<a-X||t>b+X){return}
    const lt=t-a, d=b-a, push=c.nopush?1:1.06-0.06*EI(P(t,a,b));
    el.style.transform=`scale(${push})`;
    if(c.sweep && Math.abs(t-a)<0.45){vop=1-Math.abs(t-a)/0.45; vx=(t-a+0.45)/0.9;}
    const f=CENA_FN[c.tipo]; if(f) f(el,lt,d,c);
  });
  varre.style.opacity=vop; varre.style.transform=`translateX(${(vx-0.5)*120}%)`;
}
const CENA_FN={
  titulo:(el,lt,d,c)=>{const tg=el.querySelector('.tag'); if(tg){const p=E(P(lt,0,.5)); tg.style.opacity=p; tg.style.letterSpacing=(14-6*p)+'px';}
    el.querySelectorAll('.bloco').forEach((b,k)=>palavras(b,lt,0.25+k*0.45));},
  anuncio:(el,lt,d,c)=>{const im=el.querySelector('img'); const p=EI(P(lt,0,d));
    const s=c.z0+(1-c.z0)*p; im.style.transform=`translateY(${(1-p)*c.dy}px) scale(${s})`;
    im.style.transformOrigin='50% 60%'; im.style.filter=`brightness(${0.35+0.65*E(P(lt,0,.6))})`;},
  fim:(el,lt,d,c)=>{const lg=el.querySelector('.logo img'); const p=E(P(lt,0,.7)); lg.style.opacity=p; lg.style.transform=`scale(${1.08-.08*p})`;
    el.querySelectorAll('.bloco').forEach((b,k)=>palavras(b,lt,0.35+k*0.5));
    linha(el.querySelector('svg path.l1'),lt,0.6,1.1); linha(el.querySelector('svg path.l2'),lt,0.6,1.1);},
};
"""


def cena_titulo(tag, blocos, top=760):
    bl = "".join(f'<div class="bloco" style="margin-top:{28 if i else 34}px">{palavras(b, cls)}</div>'
                 for i, (b, cls) in enumerate(blocos))
    t = f'<div class="tag">{tag}</div>' if tag else ""
    return f'<div class="txt" style="top:{top}px">{t}{bl}</div>'


def cena_anuncio(img_path):
    return f'<img src="{uri(img_path)}">'


ARCO = "M-60 1530 Q540 1390 1140 1460"


def cena_fim(blocos, logo_top=520, txt_top=780):
    bl = "".join(f'<div class="bloco" style="margin-top:{30 if i else 0}px">{palavras(b, cls)}</div>'
                 for i, (b, cls) in enumerate(blocos))
    svg = (f'<svg style="position:absolute;left:0;top:0" width="1080" height="1920"><defs><linearGradient id="g" x1="0" x2="1">'
           f'<stop offset="0" stop-color="#5CFF9A" stop-opacity="0"/><stop offset=".55" stop-color="#5CFF9A"/>'
           f'<stop offset="1" stop-color="#5CFF9A" stop-opacity="0"/></linearGradient><filter id="b"><feGaussianBlur stdDeviation="14"/></filter></defs>'
           f'<path class="l1" d="{ARCO}" stroke="url(#g)" stroke-width="20" fill="none" filter="url(#b)" opacity=".6"/>'
           f'<path class="l2" d="{ARCO}" stroke="url(#g)" stroke-width="3" fill="none"/></svg>')
    return (f'{svg}<div class="logo" style="top:{logo_top}px"><img src="{LOGO}" style="width:420px"></div>'
            f'<div class="txt" style="top:{txt_top}px;text-align:center;left:60px;right:60px">{bl}</div>')


def pagina(cenas, extra_js=""):
    """cenas: lista de dicts {tipo, html, dur, sweep?, ...params}. Retorna (html, duração total)."""
    t, desc, corpo = 0.0, [], []
    for i, c in enumerate(cenas):
        a, b = t, t + c["dur"]
        d = {k: v for k, v in c.items() if k not in ("html",)}
        d.update(a=a, b=b)
        desc.append(d)
        corpo.append(f'<div class="cena t-{c["tipo"]}" id="c{i}">{c["html"]}</div>')
        t = b
    html = (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(corpo)}'
            f'<div class="varre"></div><div class="vinheta"></div>'
            f'<script>{JS}\nconst CENAS={json.dumps(desc)};\n{extra_js}\n</script></body></html>')
    return html, t


async def filmar(html, dur, saida, tmp):
    from playwright.async_api import async_playwright
    os.makedirs(tmp, exist_ok=True)
    n = int(round(dur * FPS))
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        await pg.set_content(html, wait_until="load")
        for i in range(n):
            await pg.evaluate(f"render({i / FPS:.4f})")
            await pg.screenshot(path=os.path.join(tmp, f"{i:05d}.jpg"), type="jpeg", quality=92)
        await b.close()
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", os.path.join(tmp, "%05d.jpg"),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    "-movflags", "+faststart", saida], check=True)
    return n


def gerar(cenas, saida, extra_js="", quadros_ref=(), ref_dir=None):
    """Filma o Reel e copia quadros de referência (segundos) para ref_dir (revisão) — o primeiro vira a capa."""
    html, dur = pagina(cenas, extra_js)
    tmp = saida + "_frames"
    asyncio.run(filmar(html, dur, saida, tmp))
    refs = []
    for s in quadros_ref:
        src = os.path.join(tmp, f"{int(s * FPS):05d}.jpg")
        dst = os.path.join(ref_dir or os.path.dirname(saida), os.path.basename(saida).replace(".mp4", f"_q{int(s * 10):03d}.jpg"))
        shutil.copy(src, dst); refs.append(dst)
    shutil.rmtree(tmp)
    return dur, refs
