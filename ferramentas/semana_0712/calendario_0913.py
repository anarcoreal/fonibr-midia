"""09 a 13/12/2026 no calendário novo (Leonardo, 07/12/2026).
qua 09 QUAL APPLE COMBINA COM VOCÊ? (carrossel iPhone 14 x 15) · qui 10 Ecossistema (Reel Área de Transferência Universal)
sex 11 ESCOLHA DA SEMANA (Reel iPhone 15 Pro Max) · sáb 12 Lifestyle (Reel anéis do Apple Watch) · dom 13 História (carrossel)
Stories: 08h30 chamada, 12h e 15h anúncio oficial, 19h30 interativo (app).
Uso: python3 ferramentas/semana_0712/calendario_0913.py
"""
import os, sys, asyncio, glob, shutil
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(AQ, "..", "cinema")); sys.path.append(os.path.join(AQ, "..", "anuncio_produto")); sys.path.insert(0, AQ)
from gerar import page, hero, item, lista, ROOT, LINHA_JS, st, anuncio, ESPACO, PROD, ficha  # noqa: E402
from pecas import titulo  # noqa: E402
from cinema import gerar as filmar  # noqa: E402
from cinema import gerar as _x, cena_titulo, cena_fim, cena_anuncio, palavras  # noqa: E402
import importlib.util  # noqa: E402
_s = importlib.util.spec_from_file_location("ap", os.path.join(AQ, "..", "anuncio_produto", "gerar.py"))
ap = importlib.util.module_from_spec(_s); _s.loader.exec_module(ap)
from playwright.async_api import async_playwright  # noqa: E402

g = '<span class="g">{}</span>'.format
REF = "/tmp/claude-0/s/913656417412/scratchpad/ref_0913"
TMP = "/tmp/claude-0/s/913656417412/scratchpad/tmp_0913"
P = []  # (data, arquivo, fmt, html)
CHAMADA = "TOQUE NO PERFIL PARA VER O {} &rarr;"
CMP = ('<style>.cmp{margin-top:70px}.cmp div{padding:34px 0;border-top:1.5px solid #2C2C2E}'
       '.cmp span{display:block;font-size:30px;letter-spacing:4px;color:#8E8E93;font-weight:600}'
       '.cmp span.v{color:#30D158}.cmp b{display:block;font-size:52px;font-weight:600;margin-top:12px;letter-spacing:-1px}</style>')


def comp(tit, a, b):
    return (f'{CMP}<h1>{titulo(tit)}</h1><div class="cmp"><div><span>IPHONE 14</span><b>{a}</b></div>'
            f'<div><span class="v">IPHONE 15</span><b>{b}</b></div></div>')


def carrossel(d, base, slides):
    n = len(slides)
    for i, (inner, kind) in enumerate(slides, 1):
        P.append((d, f"{base}_{i:02d}.jpg", "feed",
                  page(inner, "feed", pg=f"{i:02d}/{n:02d}", swipe=(i == 1),
                       badge=slides[0][1] if False else None, kind=kind)))


def story(d, nome, html, pos="meio"):
    P.append((d, nome, "story", st(html, pos)))


# ============================================================ QUA 09 — QUAL APPLE COMBINA COM VOCÊ?
carrossel("2026-12-09", "foni_0830_iphone14_x_15", [
    (f'<div class="eb g" style="letter-spacing:6px;font-size:28px">QUAL APPLE COMBINA COM VOCÊ?</div>'
     + hero(f'iPhone 14 {g("ou iPhone 15?")}', "As diferenças que importam na hora de escolher"), "cover"),
    (comp("Câmera", "Grande-angular de 12 MP", "48 MP, com teleobjetiva 2x"), "inner"),
    (comp("Tela", "Super Retina XDR de 6,1&quot;", "Dynamic Island para alertas e Atividades ao Vivo"), "inner"),
    (comp("Conector", "Lightning", "USB-C"), "inner"),
    (comp("Chip", "A15 Bionic", "A16 Bionic"), "inner"),
    (lista(f'Qual {g("combina com você?")}',
           ["iPhone 14: o Apple mais em conta da linha", "iPhone 15: USB-C, Dynamic Island e câmera de 48 MP",
            "Os dois seminovos, com 8 meses de garantia"], "Preços nos stories. Chame no WhatsApp, link da bio"), "last"),
])
story("2026-12-09", "foni_story_0830_iphone14_x_15.jpg",
      page(hero(f'iPhone 14 {g("ou iPhone 15?")}', "Câmera, tela, conector e chip lado a lado", CHAMADA.format("POST")), "story"))
story("2026-12-09", "foni_story_1930_enquete_14_15.jpg",
      page(hero(f'Qual você {g("escolheria?")}', "Vote abaixo: iPhone 14 ou iPhone 15") + ESPACO, "story"), "alto")

# ============================================================ QUI 10 — ECOSSISTEMA (Reel)
story("2026-12-10", "foni_story_0830_ecossistema.jpg",
      page(hero(f'Copie no iPhone, {g("cole no Mac")}', "Sem mandar mensagem para você mesmo", CHAMADA.format("REEL")), "story"))
story("2026-12-10", "foni_story_1930_enquete_mac.jpg",
      page(hero(f'Você usa iPhone {g("e Mac juntos?")}', "Vote abaixo") + ESPACO, "story"), "alto")

# ============================================================ SEX 11 — ESCOLHA DA SEMANA (Reel)
story("2026-12-11", "foni_story_0830_escolha.jpg",
      page(hero(f'Escolha da semana: {g("iPhone 15 Pro Max")}', "Titânio, zoom óptico de 5x e botão de Ação", CHAMADA.format("REEL")), "story"))
story("2026-12-11", "foni_story_1930_caixinha_escolha.jpg",
      page(hero(f'Qual produto na próxima {g("Escolha da semana?")}', "Responda abaixo") + ESPACO, "story"), "alto")

# ============================================================ SÁB 12 — LIFESTYLE (Reel)
story("2026-12-12", "foni_story_0830_aneis.jpg",
      page(hero(f'Seu treino {g("no pulso")}', "Os três anéis do Apple Watch", CHAMADA.format("REEL")), "story"))
story("2026-12-12", "foni_story_1930_enquete_aneis.jpg",
      page(hero(f'Você fecha os anéis {g("todo dia?")}', "Vote abaixo") + ESPACO, "story"), "alto")

# ============================================================ DOM 13 — HISTÓRIA
carrossel("2026-12-13", "foni_0830_historia_iphone", [
    (f'<div class="eb g" style="letter-spacing:6px;font-size:28px">HISTÓRIA APPLE</div>'
     + hero(f'Do primeiro iPhone {g("ao USB-C")}', "Quatro momentos que mudaram o celular"), "cover"),
    (item("2007", f'O primeiro {g("iPhone")}', "Anunciado em 9 de janeiro de 2007: telefone, iPod e internet num aparelho só",
          "Tela sensível ao toque, sem teclado físico"), "inner"),
    (item("2013", f'Chega o {g("Touch ID")}', "O iPhone 5s trouxe o leitor de impressão digital no botão de início",
          "Desbloquear com o dedo virou padrão"), "inner"),
    (item("2017", f'Chega o {g("Face ID")}', "O iPhone X trouxe a tela de ponta a ponta e o desbloqueio pelo rosto",
          "O botão de início saiu de cena"), "inner"),
    (item("2023", f'Chega o {g("USB-C")}', "A linha iPhone 15 trocou o Lightning pelo USB-C, e o 15 Pro estreou o titânio",
          "Um cabo para iPhone, iPad e Mac"), "inner"),
    (lista(f'A história continua {g("na sua mão")}', ["Lacrados com 1 ano de garantia Apple", "Seminovos com 8 meses de garantia",
                                                     "Envio para todo o Brasil"], "Chame no WhatsApp, link da bio"), "last"),
])
story("2026-12-13", "foni_story_0830_historia.jpg",
      page(hero(f'Do primeiro iPhone {g("ao USB-C")}', "Quatro momentos que mudaram o celular", CHAMADA.format("POST")), "story"))
story("2026-12-13", "foni_story_1930_quiz_2007.jpg",
      page(hero(f'Em que ano o primeiro iPhone {g("foi anunciado?")}', "Responda o quiz abaixo") + ESPACO, "story"), "alto")

ANUNCIOS = [
    ("2026-12-09", "12h", "ipad11"), ("2026-12-09", "15h", "iphone15"),
    ("2026-12-10", "12h", "watchs12"), ("2026-12-10", "15h", "iphone14pro"),
    ("2026-12-11", "12h", "iphone15promax"), ("2026-12-11", "15h", "iphone17"),
    ("2026-12-12", "12h", "watchse3"), ("2026-12-12", "15h", "iphone14promax"),
    ("2026-12-13", "12h", "iphone15pro"), ("2026-12-13", "15h", "iphone17promax"),
]

# ------------------------------------------------------------------ Reels (motor cinematográfico)
FIM_PADRAO = [("Loja de verdade.|*Pode conferir*", "med"),
              ("Lacrados com 1 ano de garantia Apple|Seminovos com 8 meses de garantia|Envio para todo o Brasil", "peq"),
              ("Chame no WhatsApp, link da bio", "peq cta")]


def foto_produto(nome, altura=900):
    f = ficha(nome)
    return ap.preparar_foto(os.path.join(PROD, f["foto"]), altura, f.get("esticar", 1.0), f.get("esfumar", False), f.get("limiar", 0))


def cena_produto(uri, txt, top_txt=1380, alt=820, top_img=330, mask=False):
    m = "-webkit-mask-image:linear-gradient(#000 74%,transparent 98%);" if mask else ""
    return (f'<img class="prod" src="{uri}" style="position:absolute;left:50%;top:{top_img}px;height:{alt}px;transform:translateX(-50%);{m}">'
            f'<div class="txt bloco" style="top:{top_txt}px">{palavras(txt)}</div>')


EXTRA = r"""
CENA_FN.produto=(el,lt,d,c)=>{const im=el.querySelector('.prod'); const p=E(P(lt,0,1.0));
  im.style.opacity=p; im.style.filter=`brightness(${0.2+0.8*p})`;
  im.style.transform=`translateX(-50%) translateY(${(1-p)*80}px) scale(${(c.z||1.0)+0.05*(1-EI(P(lt,0,d)))})`;
  palavras(el.querySelector('.bloco'),lt,0.4);};
CENA_FN.copia=(el,lt,d,c)=>{
  const ip=el.querySelector('.ip'), mac=el.querySelector('.mac'), chip=el.querySelector('.chip'), alvo=el.querySelector('.alvo'), menu=el.querySelector('.menu');
  const a=E(P(lt,0,.6)); ip.style.opacity=a; mac.style.opacity=a;
  const m=E(P(lt,.7,1.0))*(1-P(lt,1.3,1.45)); menu.style.opacity=m;
  const f=EI(P(lt,1.4,2.4)); chip.style.opacity=P(lt,1.35,1.5)*(1-P(lt,2.35,2.5));
  chip.style.left=(110+f*430)+'px'; chip.style.top=(900-Math.sin(f*Math.PI)*260+f*20)+'px'; chip.style.transform=`scale(${1-0.25*f})`;
  alvo.style.opacity=E(P(lt,2.4,2.8));
  palavras(el.querySelector('.bloco'),lt,0.3);};
CENA_FN.aneis=(el,lt,d,c)=>{
  el.querySelectorAll('circle.an').forEach((r,i)=>{const L=r.getTotalLength(); const p=EI(P(lt,0.3+i*0.35,1.6+i*0.35)); r.style.strokeDasharray=L; r.style.strokeDashoffset=L*(1-p*r.dataset.v);});
  el.querySelectorAll('.rot').forEach((r,i)=>{const p=E(P(lt,0.6+i*0.35,1.1+i*0.35)); r.style.opacity=p; r.style.transform=`translateX(${(1-p)*40}px)`;});
  palavras(el.querySelector('.bloco'),lt,0.2);};
"""

IPHONE = ('<div class="ip" style="position:absolute;left:70px;top:700px;width:300px;height:620px;border-radius:56px;background:#050505;'
          'box-shadow:0 0 0 9px #1c1c1e,0 0 0 11px #3a3a3c"><div style="position:absolute;inset:40px 22px;color:#D2D2D7;font-size:25px;line-height:1.5">'
          '<b style="font-size:34px;color:#fff">Notas</b><br><span style="background:rgba(48,209,88,.35);border-radius:6px;padding:2px 6px;white-space:nowrap">Av. Paulista, 1000</span><br>São Paulo, SP</div>'
          '<div class="menu" style="position:absolute;left:30px;top:250px;background:#2c2c2e;border-radius:18px;padding:14px 26px;font-size:30px;color:#fff;opacity:0">Copiar</div></div>')
MAC = ('<div class="mac" style="position:absolute;left:480px;top:800px;width:520px;height:330px;border-radius:24px;background:#050505;'
       'box-shadow:0 0 0 9px #1c1c1e,0 0 0 11px #3a3a3c"><div style="position:absolute;inset:34px;color:#D2D2D7;font-size:26px;line-height:1.6">'
       '<b style="color:#fff;font-size:28px">Pages</b><br>Endereço da entrega:<br><span class="alvo" style="opacity:0;color:#fff">Av. Paulista, 1000</span></div>'
       '<div style="position:absolute;left:-40px;right:-40px;bottom:-38px;height:24px;border-radius:0 0 30px 30px;background:linear-gradient(#3a3a3c,#1c1c1e)"></div></div>')
CHIP = ('<div class="chip" style="position:absolute;left:150px;top:900px;background:#30D158;color:#000;font-size:30px;font-weight:600;'
        'border-radius:16px;padding:12px 22px;opacity:0;white-space:nowrap">Av. Paulista, 1000</div>')


def aneis_svg():
    cores = [("#FA114F", 300, .85), ("#A6FF00", 230, .7), ("#00F0FF", 160, .9)]
    cs = "".join(f'<circle cx="540" cy="900" r="{r}" fill="none" stroke="{c}" stroke-opacity=".18" stroke-width="58"/>'
                 f'<circle class="an" data-v="{v}" cx="540" cy="900" r="{r}" fill="none" stroke="{c}" stroke-width="58" stroke-linecap="round" transform="rotate(-90 540 900)"/>'
                 for c, r, v in cores)
    rot = "".join(f'<div class="rot" style="position:absolute;left:96px;top:{1300 + i * 70}px;font-size:46px;font-weight:600;color:{c}">{t}'
                  f'<span style="color:#A1A1A6;font-weight:400"> {s}</span></div>'
                  for i, (c, t, s) in enumerate([("#FA114F", "Movimento", "calorias ativas"), ("#A6FF00", "Exercício", "minutos de treino"),
                                                 ("#00F0FF", "Ficar em Pé", "levantar ao longo do dia")]))
    return f'<svg style="position:absolute;left:0;top:0" width="1080" height="1920">{cs}</svg>{rot}'


def reels():
    os.makedirs(TMP, exist_ok=True); os.makedirs(REF, exist_ok=True)
    out = []
    # QUI 10 — Área de Transferência Universal
    cenas = [dict(tipo="titulo", dur=2.8, html=cena_titulo("ECOSSISTEMA APPLE", [("Copie no iPhone,|*cole no Mac*", "")], top=780)),
             dict(tipo="copia", dur=4.4, html=IPHONE + MAC + CHIP + '<div class="txt bloco" style="top:1460px">' + palavras("Sem mandar|*mensagem*") + '</div>'),
             dict(tipo="titulo", dur=3.6, sweep=True, html=cena_titulo("COMO FUNCIONA", [("Mesma Conta Apple,|*Wi-Fi e Bluetooth ligados*", "med"),
                                                                                       ("Handoff ativado e aparelhos por perto", "peq")], top=720)),
             dict(tipo="titulo", dur=3.0, sweep=True, html=cena_titulo("", [("Também funciona|*com iPad*", "med"), ("Texto, fotos e vídeos", "peq")], top=820)),
             dict(tipo="fim", dur=4.0, sweep=True, html=cena_fim(FIM_PADRAO, txt_top=760))]
    out.append(("2026-12-10", "foni_reel_0830_ecossistema_copiar_colar.mp4", cenas, (2.2, 6.0, 8.5, 11.5, 16.0)))
    # SEX 11 — Escolha da semana: iPhone 15 Pro Max
    pm = foto_produto("iphone15promax")
    anu = os.path.join(TMP, "escolha_15pm.jpg"); anuncio("iphone15promax", anu)
    cenas = [dict(tipo="titulo", dur=2.8, html=cena_titulo("ESCOLHA DA SEMANA", [("iPhone 15|*Pro Max*", ""), ("Seminovo, 256 GB", "peq")], top=760)),
             dict(tipo="produto", dur=3.2, html=cena_produto(pm, "Design em|*titânio, forte e leve*")),
             dict(tipo="produto", dur=3.0, sweep=True, z=1.1, html=cena_produto(pm, "Zoom óptico|*de 5x*", top_txt=230, top_img=560)),
             dict(tipo="produto", dur=3.0, sweep=True, html=cena_produto(pm, "Botão de Ação|*e USB-C*")),
             dict(tipo="anuncio", dur=2.8, sweep=True, nopush=True, z0=1.05, dy=60, html=cena_anuncio(anu)),
             dict(tipo="fim", dur=4.0, sweep=True, html=cena_fim(FIM_PADRAO, txt_top=760))]
    out.append(("2026-12-11", "foni_reel_0830_escolha_iphone15promax.mp4", cenas, (2.2, 4.5, 7.6, 10.6, 13.0, 17.5)))
    # SÁB 12 — Lifestyle: anéis do Apple Watch
    w = foto_produto("watchse3", 900)
    anu2 = os.path.join(TMP, "aneis_se3.jpg"); anuncio("watchse3", anu2)
    cenas = [dict(tipo="titulo", dur=2.8, html=cena_titulo("LIFESTYLE", [("Seu treino|*no pulso*", "")], top=780)),
             dict(tipo="aneis", dur=4.4, html=aneis_svg() + '<div class="txt bloco" style="top:260px">' + palavras("Feche os|*três anéis*") + '</div>'),
             dict(tipo="produto", dur=3.2, sweep=True, html=cena_produto(w, "Metas diárias|*que motivam*", mask=True)),
             dict(tipo="anuncio", dur=2.8, sweep=True, nopush=True, z0=1.05, dy=60, html=cena_anuncio(anu2)),
             dict(tipo="fim", dur=4.0, sweep=True, html=cena_fim(FIM_PADRAO, txt_top=760))]
    out.append(("2026-12-12", "foni_reel_0830_lifestyle_aneis.mp4", cenas, (2.2, 5.2, 8.5, 11.0, 15.5)))
    for d, nome, cenas, refs in out:
        saida = os.path.join(ROOT, "posts", d, nome)
        dur, fs = filmar(cenas, saida, EXTRA, quadros_ref=refs, ref_dir=REF)
        shutil.copy(fs[0], saida.replace(".mp4", "_capa.jpg"))
        print(nome, f"{dur:.1f}s")


async def estaticas():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = {"feed": await b.new_page(viewport={"width": 1080, "height": 1350}),
              "story": await b.new_page(viewport={"width": 1080, "height": 1920})}
        for d, nome, fmt, html in P:
            await pg[fmt].set_content(html, wait_until="load")
            r = await pg[fmt].evaluate(LINHA_JS, 1350 if fmt == "feed" else 1920)
            if r != "ok":
                print(d, nome, "linha", r)
            await pg[fmt].screenshot(path=os.path.join(ROOT, "posts", d, nome), type="jpeg", quality=95)
        await b.close()


if __name__ == "__main__":
    for d in ["2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12", "2026-12-13"]:
        pasta = os.path.join(ROOT, "posts", d)
        for f in glob.glob(os.path.join(pasta, "*")):  # pauta antiga sai
            os.remove(f)
        os.makedirs(pasta, exist_ok=True)
    asyncio.run(estaticas())
    for d, h, fz in ANUNCIOS:
        anuncio(fz, os.path.join(ROOT, "posts", d, f"foni_story_{h}_anuncio_{fz}.jpg"))
    reels()
    shutil.rmtree(TMP, ignore_errors=True)
