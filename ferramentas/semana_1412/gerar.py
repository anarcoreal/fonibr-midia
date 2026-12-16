"""Semana 14 a 20/12/2026 (calendário fixo de 07/12).
seg 14 Produto: Reel iPad (A16) · ter 15 VOCÊ SABIA?: Reel Tocar Atrás · qua 16 QUAL APPLE: carrossel iPhone 16 x 17
qui 17 Ecossistema: Reel Apple Watch desbloqueia o Mac · sex 18 ESCOLHA DA SEMANA: Reel iPhone 17
sáb 19 Lifestyle: Reel fotos de Natal com o iPhone · dom 20 História: carrossel 10 anos de AirPods
Ajuste da análise de 13/12: retenção média ~3 s nos Reels -> gancho visual no primeiro segundo (produto ou ilustração
já na tela junto com o título) e abertura de 2,2 s.
Uso: python3 ferramentas/semana_1412/gerar.py [reels|estaticas|anuncios]
"""
import os, sys, asyncio, shutil
AQ = os.path.dirname(os.path.abspath(__file__))
S07 = os.path.join(AQ, "..", "semana_0712")
sys.path.append(os.path.join(AQ, "..", "cinema")); sys.path.append(os.path.join(AQ, "..", "anuncio_produto")); sys.path.insert(0, S07)
from gerar import page, hero, item, lista, ROOT, LINHA_JS, st, anuncio, ESPACO  # noqa: E402
import calendario_0913 as cal  # noqa: E402  (foto_produto, cena_produto, CENA_FN.produto)
from pecas import titulo  # noqa: E402
from cinema import gerar as filmar, cena_titulo, cena_fim, cena_anuncio, palavras  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

g = '<span class="g">{}</span>'.format
SCR = "/tmp/claude-0/s/615549113194/scratchpad"
REF, TMP = os.path.join(SCR, "ref_1412"), os.path.join(SCR, "tmp_1412")
P = []
CHAMADA = "TOQUE NO PERFIL PARA VER O {} &rarr;"
NB = " "


def story(d, nome, html, pos="meio"):
    P.append((d, nome, "story", st(html, pos)))


CARROSSEIS = []  # (data, base, slides): usado por stories_carrossel.py para gerar a versão 9:16


def carrossel(d, base, slides):
    import re
    CARROSSEIS.append((d, base, slides))
    n = len(slides)
    for i, (inner, kind) in enumerate(slides, 1):
        html = page(inner, "feed", pg=f"{i:02d}/{n:02d}", swipe=(i == 1), kind=kind)
        if 'class="fotos"' in inner:  # peça com produto: bloco fixo no alto e sem linha de luz
            html = re.sub(r'<div class="blk" style="[^"]*">', '<div class="blk" style="top:190px">', html, count=1)
        P.append((d, f"{base}_{i:02d}.jpg", "feed", html))


def fotos_capa(a, b, la, lb):
    col = lambda u, l: (f'<div style="text-align:center"><img class="prod" src="{u}" style="height:540px;display:block;margin:0 auto">'
                        f'<div style="margin-top:22px;font-size:28px;letter-spacing:5px;color:#8E8E93;font-weight:600">{l}</div></div>')
    return ('<div class="fotos" style="position:fixed;left:0;right:0;bottom:70px;display:flex;justify-content:center;gap:140px">'
            + col(a, la) + col(b, lb) + '</div>')


def fotos_final(cols, cta):
    c = "".join(f'<div style="width:420px"><img class="prod" src="{u}" style="height:380px;display:block;margin:0 auto">'
                f'<div style="margin-top:30px;font-size:42px;font-weight:600">{n}</div>'
                f'<div style="margin-top:10px;font-size:31px;color:#8E8E93;line-height:1.3">{t}</div></div>' for u, n, t in cols)
    return (f'<div class="fotos" style="display:flex;gap:60px;margin-top:60px">{c}</div>'
            f'<p class="cta" style="margin-top:56px">{cta}</p>')


CMP = ('<style>.cmp{margin-top:70px}.cmp div{padding:34px 0;border-top:1.5px solid #2C2C2E}'
       '.cmp span{display:block;font-size:30px;letter-spacing:4px;color:#8E8E93;font-weight:600}'
       '.cmp span.v{color:#30D158}.cmp b{display:block;font-size:50px;font-weight:600;margin-top:12px;letter-spacing:-1px;line-height:1.15}</style>')


def comp(tit, a, b, la="IPHONE 16", lb="IPHONE 17"):
    a, b = (x.replace(" MP", "\u00a0MP").replace(" GB", "\u00a0GB").replace(" Hz", "\u00a0Hz") for x in (a, b))
    return (f'{CMP}<h1>{titulo(tit)}</h1><div class="cmp"><div><span>{la}</span><b>{a}</b></div>'
            f'<div><span class="v">{lb}</span><b>{b}</b></div></div>')


# ====================================================================== estáticas
# SEG 14
story("2026-12-14", "foni_story_0830_ipad.jpg",
      page(hero(f'Um iPad {g("para o dia todo")}', "Tela de 11 polegadas, chip A16 e até 10 horas de bateria", CHAMADA.format("REEL")), "story"))
story("2026-12-14", "foni_story_1930_enquete_ipad.jpg",
      page(hero(f'Para que você usaria {g("um iPad?")}', "Vote abaixo: estudar, trabalhar ou assistir") + ESPACO, "story"), "alto")
# TER 15
story("2026-12-15", "foni_story_0830_tocar_atras.jpg",
      page(hero(f'Seu iPhone tem {g("um botão escondido")}', "Dois toques atrás e pronto", CHAMADA.format("REEL")), "story"))
story("2026-12-15", "foni_story_1930_quiz_tocar_atras.jpg",
      page(hero(f'Onde se ativa o {g("Tocar Atrás?")}', "Responda o quiz abaixo") + ESPACO, "story"), "alto")
# QUA 16
carrossel("2026-12-16", "foni_0830_iphone16_x_17", [
    ('<div class="eb g" style="letter-spacing:6px;font-size:28px">QUAL APPLE COMBINA COM VOCÊ?</div>'
     + hero(f'iPhone 16 {g("ou iPhone 17?")}', "As diferenças que importam na hora de escolher")
     + fotos_capa(cal.foto_produto("iphone16", 540), cal.foto_produto("iphone17", 540), "IPHONE 16", "IPHONE 17"), "cover"),
    (comp("Tela", "Super Retina XDR de 6,1&quot;", "6,3&quot; com ProMotion até 120 Hz e Tela Sempre Ativa"), "inner"),
    (comp("Câmeras traseiras", "Fusion de 48 MP e ultra-angular de 12 MP", "Fusion de 48 MP e ultra-angular Fusion de 48 MP"), "inner"),
    (comp("Câmera frontal", "TrueDepth de 12 MP", "Center Stage de 18 MP"), "inner"),
    (comp("Chip e armazenamento", "A18, com 128 GB", "A19, a partir de 256 GB"), "inner"),
    (f'<h1>{titulo("Qual " + g("combina com você?"))}</h1>'
     + fotos_final([(cal.foto_produto("iphone16", 380), "iPhone 16", "Menor preço. Também tem seminovo"),
                    (cal.foto_produto("iphone17", 380), "iPhone 17", "Tela de 120 Hz e selfie\u00a0de\u00a018\u00a0MP")],
                   "Lacrados com 1 ano de garantia Apple. Chame no WhatsApp, link da bio"), "last"),
])
story("2026-12-16", "foni_story_0830_iphone16_x_17.jpg",
      page(hero(f'iPhone 16 {g("ou iPhone 17?")}', "Tela, câmeras, chip e armazenamento lado a lado", CHAMADA.format("POST")), "story"))
story("2026-12-16", "foni_story_1930_enquete_16_17.jpg",
      page(hero(f'Qual você {g("escolheria?")}', "Vote abaixo: iPhone 16 ou iPhone 17") + ESPACO, "story"), "alto")
# QUI 17
story("2026-12-17", "foni_story_0830_watch_mac.jpg",
      page(hero(f'Seu Mac abre {g("com o Apple Watch")}', "Sem digitar a senha", CHAMADA.format("REEL")), "story"))
story("2026-12-17", "foni_story_1930_enquete_watch_mac.jpg",
      page(hero(f'Você já usa o Apple Watch {g("para abrir o Mac?")}', "Vote abaixo") + ESPACO, "story"), "alto")
# SEX 18
story("2026-12-18", "foni_story_0830_escolha.jpg",
      page(hero(f'Escolha da semana: {g("iPhone 17")}', "Lacrado, 256 GB, com 1 ano de garantia Apple", CHAMADA.format("REEL")), "story"))
story("2026-12-18", "foni_story_1930_caixinha_natal.jpg",
      page(hero(f'Ainda sem presente {g("de Natal?")}', "Mande abaixo o seu orçamento. A gente indica o Apple certo") + ESPACO, "story"), "alto")
# SÁB 19
story("2026-12-19", "foni_story_0830_fotos_natal.jpg",
      page(hero(f'Fotos de Natal {g("com o iPhone")}', "Modo Noite, Live Photos e Retrato", CHAMADA.format("REEL")), "story"))
story("2026-12-19", "foni_story_1930_enquete_fotos.jpg",
      page(hero(f'Você usa o Modo Noite {g("do iPhone?")}', "Vote abaixo") + ESPACO, "story"), "alto")
# DOM 20
carrossel("2026-12-20", "foni_0830_historia_airpods", [
    ('<div class="eb g" style="letter-spacing:6px;font-size:28px">HISTÓRIA APPLE</div>'
     + hero(f'10 anos {g("de AirPods")}', "Da música no bolso ao cancelamento de ruído"), "cover"),
    (item("2001", f'Mil músicas {g("no bolso")}', "Em 23 de outubro de 2001, a Apple apresentou o iPod",
          "A música passou a ir com você para qualquer lugar"), "inner"),
    (item("2016", f'Chegam os {g("AirPods")}', "Em 13 de dezembro de 2016: sem fio, chip W1 e até 5 horas de música por carga",
          "Com o estojo, mais de 24 horas de bateria"), "inner"),
    (item("2019", f'Chega o {g("AirPods Pro")}', "Os AirPods ganham cancelamento ativo de ruído",
          "Silêncio no ônibus, no avião e no escritório"), "inner"),
    (item("2025", f'Chega o {g("AirPods Pro 3")}', "Até 2x mais cancelamento de ruído que a geração anterior",
          "E sensor de frequência cardíaca para os treinos"), "inner"),
    (lista(f'A próxima geração {g("no seu ouvido")}', ["AirPods lacrados com 1 ano de garantia Apple", "Envio para todo o Brasil",
                                                       "Estamos no Reclame Aqui, pode conferir"],
           "Pergunte pelos AirPods no WhatsApp, link da bio"), "last"),
])
story("2026-12-20", "foni_story_0830_historia_airpods.jpg",
      page(hero(f'10 anos {g("de AirPods")}', "Do iPod ao AirPods Pro 3", CHAMADA.format("POST")), "story"))
story("2026-12-20", "foni_story_1930_quiz_airpods.jpg",
      page(hero(f'Em que ano chegaram {g("os primeiros AirPods?")}', "Responda o quiz abaixo") + ESPACO, "story"), "alto")

ANUNCIOS = []  # anúncios do story agora saem de extras.py (4 por dia, com variação de cor)

# ====================================================================== Reels
FIM = [("Loja de verdade.|*Pode conferir*", "med"),
       ("Lacrados com 1 ano de garantia Apple|Seminovos com 8 meses de garantia|Envio para todo o Brasil", "peq"),
       ("Chame no WhatsApp, link da bio", "peq cta")]

EXTRA = cal.EXTRA + r"""
CENA_FN.abre=(el,lt,d,c)=>{const im=el.querySelector('.prod'); if(im){const p=E(P(lt,0,.9));
    im.style.opacity=.15+.85*p; im.style.filter=`brightness(${0.3+0.7*p})`;
    im.style.transform=`translateX(-50%) translateY(${(1-p)*60}px) scale(${1.04-0.04*EI(P(lt,0,d))})`;}
  const tg=el.querySelector('.tag'); if(tg){const p=E(P(lt,0,.4)); tg.style.opacity=p; tg.style.letterSpacing=(14-6*p)+'px';}
  el.querySelectorAll('.bloco').forEach((b,k)=>palavras(b,lt,0.1+k*0.4));
  const ex=el.querySelector('.ex'); if(ex&&CENA_FN[ex.dataset.fn]) CENA_FN[ex.dataset.fn](el,lt,d,c);};
CENA_FN.toque=(el,lt,d,c)=>{
  el.querySelectorAll('.rip').forEach((r,i)=>{const t0=0.55+i*0.38; const p=P(lt,t0,t0+0.6);
    r.style.opacity=(p>0&&p<1)?(1-p):0; r.style.transform=`translate(-50%,-50%) scale(${0.3+1.6*p})`;});
  const dedo=el.querySelector('.dedo'); const tap=(x)=>Math.max(0,1-Math.abs(x)*8);
  dedo.style.opacity=E(P(lt,0.2,0.45))*(1-P(lt,1.5,1.7));
  dedo.style.transform=`translate(-50%,-50%) scale(${1-0.18*(tap(lt-0.55)+tap(lt-0.93))})`;
  const luz=el.querySelector('.feixe'); luz.style.opacity=E(P(lt,1.4,1.9));
  const rot=el.querySelector('.rot'); rot.style.opacity=E(P(lt,1.7,2.1));
  if(el.querySelector('.bloco')) palavras(el.querySelector('.bloco'),lt,0.15);};
CENA_FN.desbloq=(el,lt,d,c)=>{
  const w=el.querySelector('.relogio'); const a=E(P(lt,0,.6)); w.style.opacity=a; w.style.transform=`translateY(${(1-a)*50}px)`;
  el.querySelectorAll('.onda').forEach((o,i)=>{const t0=0.7+i*0.22; const p=P(lt,t0,t0+0.7); o.style.opacity=(p>0&&p<1)?(1-p)*.9:0;
     o.style.transform=`translate(-50%,-50%) scale(${0.4+1.4*p})`;});
  const ab=P(lt,1.6,1.9); el.querySelector('.cad-f').style.opacity=1-ab; el.querySelector('.cad-a').style.opacity=ab;
  const tela=el.querySelector('.tela-mac'); tela.style.filter=`brightness(${0.45+0.55*E(P(lt,1.7,2.3))})`;
  el.querySelector('.ok').style.opacity=E(P(lt,1.9,2.4));
  palavras(el.querySelector('.bloco'),lt,0.15);};
CENA_FN.bokeh=(el,lt,d,c)=>{
  el.querySelectorAll('.bk').forEach((b,i)=>{const f=0.55+0.45*Math.sin(lt*2.2+i*1.7); b.style.opacity=E(P(lt,0,.8))*f;});
  const lua=el.querySelector('.lua'); if(lua){const p=E(P(lt,.9,1.3)); lua.style.opacity=p; lua.style.transform=`scale(${1.3-0.3*p})`;}
  const cnt=el.querySelector('.cnt'); if(cnt){const s=Math.max(1,3-Math.floor(P(lt,1.4,d-0.3)*3)); cnt.textContent=s+'s'; cnt.style.opacity=P(lt,1.3,1.5);}
  palavras(el.querySelector('.bloco'),lt,0.15);};
"""

# iPhone visto de trás, com câmera, dedo, ondas de toque e feixe da lanterna
IP_TRAS = ('<div style="position:absolute;left:50%;top:640px;width:400px;height:820px;margin-left:-200px;border-radius:70px;'
           'background:linear-gradient(160deg,#2a2a2e,#121214);box-shadow:0 0 0 8px #3a3a3c,0 40px 120px rgba(0,0,0,.8)">'
           '<div style="position:absolute;left:34px;top:34px;width:170px;height:170px;border-radius:44px;background:#1c1c1e;box-shadow:inset 0 0 0 2px #3a3a3c">'
           '<div style="position:absolute;left:22px;top:22px;width:62px;height:62px;border-radius:50%;background:#050505;box-shadow:0 0 0 6px #2c2c2e"></div>'
           '<div style="position:absolute;left:22px;top:92px;width:62px;height:62px;border-radius:50%;background:#050505;box-shadow:0 0 0 6px #2c2c2e"></div>'
           '<div style="position:absolute;left:116px;top:30px;width:22px;height:22px;border-radius:50%;background:#f5e9c8"></div></div></div>'
           '<div class="feixe" style="position:absolute;left:0;top:0;width:1080px;height:1920px;opacity:0;'
           'background:radial-gradient(circle at 476px 700px,rgba(255,248,220,.75) 0,rgba(255,248,220,.25) 120px,transparent 420px)"></div>'
           + "".join('<div class="rip" style="position:absolute;left:540px;top:1110px;width:260px;height:260px;border-radius:50%;'
                     'border:5px solid #30D158;opacity:0"></div>' for _ in range(2))
           + '<div class="dedo" style="position:absolute;left:540px;top:1110px;width:130px;height:130px;border-radius:50%;'
           'background:rgba(245,245,247,.9);box-shadow:0 0 40px rgba(255,255,255,.4);opacity:0"></div>'
           '<div class="rot" style="position:absolute;left:0;right:0;top:1530px;text-align:center;font-size:44px;font-weight:600;color:#30D158;opacity:0">Lanterna acesa</div>')


def mac_watch(uri_w):
    onda = "".join('<div class="onda" style="position:absolute;left:250px;top:1380px;width:300px;height:300px;border-radius:50%;'
                   'border:4px solid #30D158;opacity:0"></div>' for _ in range(3))
    cad = ('<svg class="cad-{k}" width="70" height="90" viewBox="0 0 70 90" style="position:absolute;left:50%;top:70px;margin-left:-35px;opacity:{o}">'
           '<path d="{p}" fill="none" stroke="#F5F5F7" stroke-width="7"/><rect x="5" y="40" width="60" height="46" rx="10" fill="#F5F5F7"/></svg>')
    return ('<div style="position:absolute;left:330px;top:620px;width:690px;height:440px;border-radius:26px;background:#050505;'
            'box-shadow:0 0 0 10px #1c1c1e,0 0 0 12px #3a3a3c">'
            '<div class="tela-mac" style="position:absolute;inset:22px;border-radius:12px;'
            'background:radial-gradient(circle at 30% 20%,#2b4f7a,#0d1b2e 55%,#05080d);text-align:center">'
            + cad.format(k="f", o=1, p="M15 42 V28 a20 20 0 0 1 40 0 V42")
            + cad.format(k="a", o=0, p="M15 42 V28 a20 20 0 0 1 40 0 V22")
            + '<div style="position:absolute;left:0;right:0;top:170px;font-size:64px;color:#fff;font-weight:600">10:09</div>'
            '<div class="ok" style="position:absolute;left:0;right:0;top:290px;font-size:30px;color:#30D158;opacity:0">'
            'Desbloqueado com o Apple Watch</div></div>'
            '<div style="position:absolute;left:-50px;right:-50px;bottom:-40px;height:26px;border-radius:0 0 34px 34px;'
            'background:linear-gradient(#3a3a3c,#1c1c1e)"></div></div>' + onda
            + f'<img class="relogio" src="{uri_w}" style="position:absolute;left:60px;top:1130px;height:520px;'
            '-webkit-mask-image:linear-gradient(#000 74%,transparent 98%)">')


def bokeh(lua=True, fixo=False):
    import random
    random.seed(19)
    cores = ["#ffd27a", "#ff6b6b", "#7ad7ff", "#9dff9a", "#ffe9b0"]
    cls, op = ("bk0", .8) if fixo else ("bk", 0)
    bk = ""
    for _ in range(26):
        r = random.randint(40, 120)
        bk += (f'<div class="{cls}" style="position:absolute;left:{random.randint(30, 810)}px;top:{random.randint(60, 760)}px;'
               f'width:{r}px;height:{r}px;margin:-{r // 2}px;border-radius:50%;background:{random.choice(cores)};'
               f'filter:blur({random.randint(4, 14)}px);opacity:{op}"></div>')
    vis = ('<div style="position:absolute;left:120px;top:560px;width:840px;height:820px;border-radius:30px;overflow:hidden;'
           'box-shadow:0 0 0 3px #2c2c2e;background:#05060a">' + bk + '</div>')
    ui = ('<div class="lua" style="position:absolute;left:160px;top:600px;display:flex;align-items:center;gap:12px;opacity:0;'
          'background:rgba(0,0,0,.55);border-radius:30px;padding:10px 22px"><svg width="40" height="40" viewBox="0 0 40 40">'
          '<path d="M27 6a15 15 0 1 0 8 22A12 12 0 0 1 27 6z" fill="#FFD60A"/></svg>'
          '<span class="cnt" style="font-size:34px;font-weight:600;color:#FFD60A">3s</span></div>') if lua else ""
    return vis + ui


def reels():
    os.makedirs(TMP, exist_ok=True); os.makedirs(REF, exist_ok=True)
    out = []

    def abre(tag, titulo_txt, uri=None, alt=900, top_img=780, extra="", sub=None, top_txt=300, mask=False, fundo=""):
        m = "-webkit-mask-image:linear-gradient(#000 74%,transparent 98%);" if mask else ""
        img = (f'<img class="prod" src="{uri}" style="position:absolute;left:50%;top:{top_img}px;height:{alt}px;transform:translateX(-50%);{m}">'
               if uri else "")
        t = f'<div class="tag">{tag}</div>' if tag else ""
        sb = f'<div class="bloco" style="margin-top:26px">{palavras(sub, "peq")}</div>' if sub else ""
        return fundo + img + extra + f'<div class="txt" style="top:{top_txt}px">{t}<div class="bloco" style="margin-top:30px">{palavras(titulo_txt)}</div>{sb}</div>'

    # SEG 14 — iPad (A16)
    ip = cal.foto_produto("ipad11", 820)
    anu = os.path.join(TMP, "ipad11.jpg"); anuncio("ipad11", anu)
    cenas = [dict(tipo="abre", dur=2.4, html=abre("PRODUTO DA SEMANA", "Um iPad|*para o dia todo*", ip, 820, 820)),
             dict(tipo="produto", dur=3.0, sweep=True, html=cal.cena_produto(ip, "Tela Liquid Retina|*de 11 polegadas*", alt=760, top_img=360, top_txt=1300)),
             dict(tipo="titulo", dur=3.0, sweep=True, html=cena_titulo("BATERIA", [("Até 10 horas|*longe da tomada*", ""), ("Navegando na internet por Wi-Fi ou assistindo a vídeos", "peq")], top=740)),
             dict(tipo="anuncio", dur=2.8, sweep=True, nopush=True, z0=1.12, dy=70, html=cena_anuncio(anu)),
             dict(tipo="fim", dur=3.2, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-14", "foni_reel_0830_ipad.mp4", cenas))

    # TER 15 — VOCÊ SABIA? Tocar Atrás
    cenas = [dict(tipo="abre", dur=2.4, html=abre("VOCÊ SABIA?", "Seu iPhone tem|*um botão escondido*",
                                                 extra=IP_TRAS.replace('class="feixe"', 'class="feixe0"').replace('class="rip"', 'class="r0"')
                                                 .replace('class="dedo"', 'class="d0"').replace('class="rot"', 'class="o0"').replace('top:640px', 'top:800px'), top_txt=260)),
             dict(tipo="toque", dur=3.4, sweep=True, html=IP_TRAS + '<div class="txt bloco" style="top:260px">' + palavras("Toque duas vezes|*atrás do iPhone*") + '</div>'),
             dict(tipo="titulo", dur=2.6, sweep=True, html=cena_titulo("VOCÊ ESCOLHE A AÇÃO", [("Lanterna, captura|*de tela e mais*", ""),
                                                                                         ("Dá para usar dois ou três toques, cada um com uma ação", "peq")], top=740)),
             dict(tipo="titulo", dur=3.4, sweep=True, html=cena_titulo("COMO ATIVAR", [("Ajustes|*Acessibilidade*|*Toque*|*Tocar Atrás*", "med"),
                                                                                  ("Escolha Toque Duplo ou Toque Triplo", "peq")], top=620)),
             dict(tipo="fim", dur=3.2, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-15", "foni_reel_0830_vocesabia_tocar_atras.mp4", cenas))

    # QUI 17 — Ecossistema: Apple Watch desbloqueia o Mac
    w = cal.foto_produto("watchs12", 520); wg = cal.foto_produto("watchs12", 900)
    cenas = [dict(tipo="abre", dur=2.4, html=abre("ECOSSISTEMA APPLE", "Seu Mac abre|*com o Apple Watch*", wg, 900, 780, mask=True)),
             dict(tipo="desbloq", dur=3.6, sweep=True, html=mac_watch(w) + '<div class="txt bloco" style="top:260px">' + palavras("Chegou perto,|*desbloqueou*") + '</div>'),
             dict(tipo="titulo", dur=2.8, sweep=True, html=cena_titulo("E TEM MAIS", [("Aprove senhas|*no pulso*", ""),
                                                                                  ("Toque duas vezes no botão lateral do Apple Watch", "peq")], top=760)),
             dict(tipo="titulo", dur=3.4, sweep=True, html=cena_titulo("COMO ATIVAR", [("Ajustes do Sistema|*Touch ID e Senha*", "med"),
                                                                                  ("Mesma Conta Apple, Wi-Fi e Bluetooth ligados e código no Apple Watch", "peq")], top=700)),
             dict(tipo="fim", dur=3.2, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-17", "foni_reel_0830_ecossistema_watch_mac.mp4", cenas))

    # SEX 18 — ESCOLHA DA SEMANA: iPhone 17
    i17 = cal.foto_produto("iphone17", 900)
    anu = os.path.join(TMP, "iphone17.jpg"); anuncio("iphone17", anu)
    cenas = [dict(tipo="abre", dur=2.4, html=abre("ESCOLHA DA SEMANA", "iPhone 17|*lacrado*", i17, 900, 760, sub="256 GB, 1 ano de garantia Apple")),
             dict(tipo="produto", dur=3.0, sweep=True, html=cal.cena_produto(i17, "Tela de 6,3&quot;|*com ProMotion até 120 Hz*")),
             dict(tipo="produto", dur=3.0, sweep=True, html=cal.cena_produto(i17, "Selfie Center Stage|*de 18 MP*")),
             dict(tipo="anuncio", dur=2.8, sweep=True, nopush=True, z0=1.12, dy=70, html=cena_anuncio(anu)),
             dict(tipo="fim", dur=3.2, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-18", "foni_reel_0830_escolha_iphone17.mp4", cenas))

    # SÁB 19 — Lifestyle: fotos de Natal
    cenas = [dict(tipo="abre", dur=2.4, html=abre("LIFESTYLE", "Fotos de Natal|*com o iPhone*", cal.foto_produto("iphone17", 900), 900, 760, top_txt=260)),
             dict(tipo="bokeh", dur=3.4, sweep=True, html=bokeh(True).replace("height:820px", "height:680px", 1) + '<div class="txt bloco" style="top:1300px">'
                  + palavras("Modo Noite:|*liga sozinho em pouca luz*") + '<div style="margin-top:22px">' + palavras("Segure firme até terminar", "peq") + '</div>' + '</div>'),
             dict(tipo="titulo", dur=3.0, sweep=True, html=cena_titulo("DICA 2", [("Live Photos:|*escolha o melhor instante*", "med"),
                                                                              ("Depois, em Editar, troque a foto principal. Ninguém de olho fechado", "peq")], top=720)),
             dict(tipo="titulo", dur=2.8, sweep=True, html=cena_titulo("DICA 3", [("Retrato:|*fundo desfocado*", "med"),
                                                                              ("A família em destaque na frente da árvore", "peq")], top=760)),
             dict(tipo="fim", dur=3.2, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-19", "foni_reel_0830_lifestyle_fotos_natal.mp4", cenas))

    so = os.environ.get("SO")
    for d, nome, cenas in out:
        if so and d not in so.split(","):
            continue
        os.makedirs(os.path.join(ROOT, "posts", d), exist_ok=True)
        t, marcas = 0, []
        for c in cenas:
            marcas.append(round(t + min(c["dur"] - 0.3, 2.0 if c["tipo"] != "abre" else c["dur"] - 0.25), 2)); t += c["dur"]
        saida = os.path.join(ROOT, "posts", d, nome)
        dur, fs = filmar(cenas, saida, EXTRA, quadros_ref=marcas, ref_dir=REF)
        shutil.copy(fs[0], saida.replace(".mp4", "_capa.jpg"))
        print(nome, f"{dur:.1f}s", marcas)


async def estaticas():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = {"feed": await b.new_page(viewport={"width": 1080, "height": 1350}),
              "story": await b.new_page(viewport={"width": 1080, "height": 1920})}
        for d, nome, fmt, html in P:
            os.makedirs(os.path.join(ROOT, "posts", d), exist_ok=True)
            await pg[fmt].set_content(html, wait_until="load")
            if 'class="fotos"' in html:
                await pg[fmt].evaluate("() => document.querySelectorAll('svg.glow').forEach(x => x.remove())"); r = "ok"
            else:
                r = await pg[fmt].evaluate(LINHA_JS, 1350 if fmt == "feed" else 1920)
            if r != "ok":
                print(d, nome, "linha", r)
            await pg[fmt].screenshot(path=os.path.join(ROOT, "posts", d, nome), type="jpeg", quality=95)
        await b.close()


if __name__ == "__main__":
    qual = sys.argv[1:] or ["estaticas", "anuncios", "reels"]
    if "estaticas" in qual:
        asyncio.run(estaticas())
    if "anuncios" in qual:
        for d, h, fz in ANUNCIOS:
            os.makedirs(os.path.join(ROOT, "posts", d), exist_ok=True)
            anuncio(fz, os.path.join(ROOT, "posts", d, f"foni_story_{h}_anuncio_{fz}.jpg"))
    if "reels" in qual:
        reels()
    shutil.rmtree(TMP, ignore_errors=True)
