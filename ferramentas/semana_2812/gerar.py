"""Semana 28/12/2026 a 03/01/2027 (calendário fixo de 07/12; regra de 15/12: conteúdo do feed completo no story às 08h30).
seg 28 Produto: Reel Apple Watch Series 12 (metas de 2027) · ter 29 VOCÊ SABIA?: Reel print da página completa (PDF)
qua 30 QUAL APPLE: carrossel iPhone 17 Pro Max x 18 Pro Max · qui 31 Ecossistema: Reel compartilhar a senha do Wi-Fi (visitas na virada)
sex 01 ESCOLHA DA SEMANA: Reel iPhone 17 Pro Max (o Reel de 25/12, que não foi publicado) · sáb 02 Lifestyle: Reel férias com o iPad
dom 03 História: carrossel da câmera do iPhone, do 11 ao 18 Pro (com a foto de cada aparelho)
Ajustes da análise de 27/12: comparativo (melhor post da semana) mantido; domingo de história com foto do produto em cada slide;
categorias além do iPhone (Watch na segunda, iPad no sábado). Especificações de support.apple.com.
Uso: python3 ferramentas/semana_2812/gerar.py [estaticas|reels]   (SO=2026-12-28,... filtra Reels)
"""
import os, sys, asyncio, shutil
AQ = os.path.dirname(os.path.abspath(__file__))
S07 = os.path.join(AQ, "..", "semana_0712")
sys.path.append(os.path.join(AQ, "..", "cinema")); sys.path.append(os.path.join(AQ, "..", "anuncio_produto")); sys.path.insert(0, S07)
from gerar import page, hero, item, lista, ROOT, LINHA_JS, st, ESPACO, ficha, AP, PROD  # noqa: E402
import calendario_0913 as cal  # noqa: E402
from pecas import titulo  # noqa: E402
from cinema import gerar as filmar, cena_titulo, cena_fim, cena_anuncio, palavras  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402
import subprocess  # noqa: E402

g = '<span class="g">{}</span>'.format
SCR = os.environ.get("SCR", "/tmp/claude-0/-home-claude-fonibr-midia/91a8a294-8464-55f1-b425-c5fdf121cec0/scratchpad")
REF, TMP = os.path.join(SCR, "ref_2812"), os.path.join(SCR, "tmp_2812")
P = []
CHAMADA = "TOQUE NO PERFIL PARA VER O {} &rarr;"
NB = "\u00a0"
MASK = "-webkit-mask-image:linear-gradient(#000 74%,transparent 98%);"

# Nomes oficiais da Apple no Brasil para as cores (apple.com/br): substituem os nomes em inglês das fichas
CORES = {"iphone18pro": "Preto, Prateado, Glacial:#b7cbe0 ou Bordô:#6e2335",
         "iphone18promax": "Preto, Prateado, Glacial:#b7cbe0 ou Bordô:#6e2335",
         "iphone17promax": "Laranja-cósmico:#f07a2a, Azul-intenso:#2f4a7a ou Prateado",
         "iphone17pro": "Laranja-cósmico:#f07a2a"}


def anuncio(nome, saida, foto=None, extra=None):
    """Anúncio oficial (anuncio_produto/gerar.py) com a ficha aprovada; troca só a foto da cor e o nome oficial das cores."""
    f = ficha(nome); fp = f.pop("foto"); f.update(extra or {})
    if nome in CORES:
        f["cores"] = CORES[nome]
    args = [sys.executable, os.path.join(AP, "gerar.py"), "--foto", os.path.join(PROD, foto or fp), "--saida", saida]
    for k, v in f.items():
        args += ([f"--{k}"] if v else []) if k in ("esfumar", "cortado") else [f"--{k}", str(v)]
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL)


def story(d, nome, html, pos="meio"):
    P.append((d, nome, "story", st(html, pos)))


CARROSSEIS = []  # (data, base, slides): usado por stories_carrossel.py (versão 9:16)


def carrossel(d, base, slides):
    import re
    CARROSSEIS.append((d, base, slides))
    n = len(slides)
    for i, (inner, kind) in enumerate(slides, 1):
        html = page(inner, "feed", pg=f"{i:02d}/{n:02d}", swipe=(i == 1), kind=kind)
        if 'class="fotos"' in inner:
            html = re.sub(r'<div class="blk" style="[^"]*">', '<div class="blk" style="top:190px">', html, count=1)
        P.append((d, f"{base}_{i:02d}.jpg", "feed", html))


def fotos_capa(a, b, la, lb, mask=""):
    col = lambda u, l: (f'<div style="text-align:center"><img class="prod" src="{u}" style="height:540px;display:block;margin:0 auto;{mask}">'
                        f'<div style="margin-top:22px;font-size:28px;letter-spacing:5px;color:#8E8E93;font-weight:600">{l}</div></div>')
    return ('<div class="fotos" style="position:fixed;left:0;right:0;bottom:70px;display:flex;justify-content:center;gap:140px">'
            + col(a, la) + col(b, lb) + '</div>')


def fotos_final(cols, cta, mask=""):
    c = "".join(f'<div style="width:420px"><img class="prod" src="{u}" style="height:380px;display:block;margin:0 auto;{mask}">'
                f'<div style="margin-top:30px;font-size:42px;font-weight:600">{n}</div>'
                f'<div style="margin-top:10px;font-size:31px;color:#8E8E93;line-height:1.3">{t}</div></div>' for u, n, t in cols)
    return (f'<div class="fotos" style="display:flex;gap:60px;margin-top:60px">{c}</div>'
            f'<p class="cta" style="margin-top:56px">{cta}</p>')


CMP = ('<style>.cmp{margin-top:70px}.cmp div{padding:34px 0;border-top:1.5px solid #2C2C2E}'
       '.cmp span{display:block;font-size:30px;letter-spacing:4px;color:#8E8E93;font-weight:600}'
       '.cmp span.v{color:#30D158}.cmp b{display:block;font-size:50px;font-weight:600;margin-top:12px;letter-spacing:-1px;line-height:1.15;text-wrap:balance}</style>')


def nb(x):
    for u in (" mm", " horas", " nits", " min", " GB", " MP", " Hz", " núcleos"):
        x = x.replace(u, NB + u.strip())
    return x


def comp(tit, a, b, la="IPHONE 17 PRO MAX", lb="IPHONE 18 PRO MAX"):
    return (f'{CMP}<h1>{titulo(tit)}</h1><div class="cmp"><div><span>{la}</span><b>{nb(a)}</b></div>'
            f'<div><span class="v">{lb}</span><b>{nb(b)}</b></div></div>')



def fp(fz, arq, alt):
    """Foto de catálogo de produtos/ com os parâmetros de recorte da ficha do modelo."""
    f = ficha(fz)
    return cal.ap.preparar_foto(os.path.join(PROD, arq), alt, f.get("esticar", 1.0), f.get("esfumar", False), f.get("limiar", 0))


def foto_um(u, rot, alt=500):
    return ('<div class="fotos" style="position:fixed;left:0;right:0;bottom:70px;display:flex;justify-content:center;gap:140px">'
            f'<div style="text-align:center"><img class="prod" src="{u}" style="height:{alt}px;display:block;margin:0 auto">'
            f'<div style="margin-top:22px;font-size:28px;letter-spacing:5px;color:#8E8E93;font-weight:600">{rot}</div></div></div>')


def hist(ano, tit, corpo, u, rot):
    return f'<div class="eb g">{ano}</div><h1>{titulo(tit)}</h1><p class="bd w">{nb(corpo)}</p>' + foto_um(u, rot)


# ====================================================================== estáticas
# SEG 28 — Apple Watch Series 12
story("2026-12-28", "foni_story_0830_watch_s12.jpg",
      page(hero(f'Suas metas de 2027 {g("no pulso")}', "Apple Watch Series 12: sono, treino e saúde", CHAMADA.format("REEL")), "story"))
story("2026-12-28", "foni_story_1930_enquete_metas.jpg",
      page(hero(f'Sua meta {g("para 2027?")}', "Vote abaixo: dormir melhor, treinar mais ou cuidar da saúde") + ESPACO, "story"), "alto")
# TER 29 — VOCÊ SABIA? print da página completa
story("2026-12-29", "foni_story_0830_pagina_completa.jpg",
      page(hero(f'Print da página {g("inteira, de uma vez")}', "No Safari, o iPhone captura a página completa em PDF", CHAMADA.format("REEL")), "story"))
story("2026-12-29", "foni_story_1930_quiz_pagina.jpg",
      page(hero(f'Onde o print da página completa {g("é salvo?")}', "Responda o quiz abaixo") + ESPACO, "story"), "alto")
# QUA 30 — QUAL APPLE: iPhone 17 Pro Max x 18 Pro Max
i17c = cal.foto_produto("iphone17promax", 430); i18c = cal.foto_produto("iphone18promax", 430)
carrossel("2026-12-30", "foni_0830_iphone17promax_x_18promax", [
    ('<div class="eb g" style="letter-spacing:6px;font-size:28px">QUAL APPLE COMBINA COM VOCÊ?</div>'
     + hero(f'iPhone 17 Pro Max {g("ou 18 Pro Max?")}', "O que muda de uma geração para a outra")
     + fotos_capa(i17c, i18c, "17 PRO MAX", "18 PRO MAX").replace("height:540px", "height:430px").replace("gap:140px", "gap:90px"), "cover"),
    (comp("Chip", "A19 Pro, com GPU de 6 núcleos", "A20 Pro, com GPU de 7 núcleos"), "inner"),
    (comp("Câmera principal", "Fusion de 48 MP, abertura ƒ/1.78", "Fusion de 48 MP com abertura variável, de ƒ/1.48 a ƒ/4.0"), "inner"),
    (comp("Bateria", "Até 39 horas de reprodução de vídeo", "Até 45 horas de reprodução de vídeo"), "inner"),
    (f'{CMP}<h1>{titulo("O que os dois " + g("têm em comum"))}</h1><div class="cmp">'
     f'<div><span>TELA</span><b>6,9&quot; com ProMotion até 120{NB}Hz</b></div>'
     f'<div><span>ZOOM</span><b>Qualidade óptica de até 8x</b></div>'
     f'<div><span>SELFIE</span><b>Câmera Center Stage de 18{NB}MP</b></div></div>', "inner"),
    (f'<h1>{titulo("Qual " + g("combina com você?"))}</h1>'
     + fotos_final([(cal.foto_produto("iphone17promax", 380), "17 Pro Max", f"Três câmeras de 48{NB}MP e até 39{NB}horas de vídeo"),
                    (cal.foto_produto("iphone18promax", 380), "18 Pro Max", f"Abertura variável e até 45{NB}horas de vídeo")],
                   "Os dois lacrados, com 1 ano de garantia Apple. Chame no WhatsApp, link da bio"), "last"),
])
story("2026-12-30", "foni_story_0830_iphone17promax_x_18promax.jpg",
      page(hero(f'iPhone 17 Pro Max {g("ou 18 Pro Max?")}', "Chip, câmera e bateria lado a lado", CHAMADA.format("POST")), "story"))
story("2026-12-30", "foni_story_1930_enquete_promax.jpg",
      page(hero(f'Qual você {g("escolheria?")}', "Vote abaixo: 17 Pro Max ou 18 Pro Max") + ESPACO, "story"), "alto")
# QUI 31 — Ecossistema: compartilhar a senha do Wi-Fi
story("2026-12-31", "foni_story_0830_wifi.jpg",
      page(hero(f'Visitas na virada? {g("Compartilhe o Wi-Fi")}', "Sem ditar a senha: do seu iPhone para o aparelho da visita", CHAMADA.format("REEL")), "story"))
story("2026-12-31", "foni_story_1930_quiz_wifi.jpg",
      page(hero(f'Para receber o seu Wi-Fi, {g("onde a visita precisa estar?")}', "Dica: é um app do iPhone. Responda o quiz abaixo") + ESPACO, "story"), "alto")
# SEX 01 — ESCOLHA DA SEMANA: iPhone 17 Pro Max (Reel pronto de 25/12, copiado em reels())
story("2027-01-01", "foni_story_0830_escolha.jpg",
      page(hero(f'Escolha da semana: {g("iPhone 17 Pro Max")}', "Lacrado, 256 GB, com 1 ano de garantia Apple", CHAMADA.format("REEL")), "story"))
story("2027-01-01", "foni_story_1930_caixinha_promax.jpg",
      page(hero(f'Dúvida sobre o {g("iPhone 17 Pro Max?")}', "Mande na caixinha abaixo. A gente responde nos stories") + ESPACO, "story"), "alto")
# SÁB 02 — Lifestyle: férias com o iPad
story("2027-01-02", "foni_story_0830_ipad_ferias.jpg",
      page(hero(f'Férias com o iPad, {g("a tela grande da viagem")}', "Vídeos, desenhos e anotações em 11 polegadas", CHAMADA.format("REEL")), "story"))
story("2027-01-02", "foni_story_1930_enquete_ipad.jpg",
      page(hero(f'Nas férias, o iPad {g("é para quê?")}', "Vote abaixo: filmes, estudo ou desenho") + ESPACO, "story"), "alto")
# DOM 03 — História: a câmera do iPhone
carrossel("2027-01-03", "foni_0830_historia_camera", [
    ('<div class="eb g" style="letter-spacing:6px;font-size:28px">HISTÓRIA APPLE</div>'
     + hero(f'Como a câmera {g("do iPhone evoluiu")}', "Quatro saltos, do iPhone 11 ao 18 Pro")
     + fotos_capa(fp("iphone11", "iphone-11/iphone11_roxo.png", 540), fp("iphone18pro", "iphone-18-pro/iphone18pro_burgundy.png", 540),
                  "IPHONE 11", "IPHONE 18 PRO"), "cover"),
    (hist("2019", f'Ultra-angular {g("e Modo Noite")}', "O iPhone 11 ganha uma segunda câmera, ultra-angular, e fotos em pouca luz sem flash",
          fp("iphone11", "iphone-11/iphone11_roxo.png", 500), "IPHONE 11"), "inner"),
    (hist("2022", f'Câmera principal {g(f"de 48{NB}MP")}', "O iPhone 14 Pro estreia a primeira câmera principal de 48 MP em um iPhone",
          fp("iphone14pro", "iphone-14-pro/iphone14pro_roxo.png", 500), "IPHONE 14 PRO"), "inner"),
    (hist("2023", f'Zoom óptico {g("de 5x")}', "A teleobjetiva do iPhone 15 Pro Max leva o zoom óptico a 5x, o maior até então em um iPhone",
          fp("iphone15promax", "iphone-15-pro/iphone15pro_natural.png", 500), "IPHONE 15 PRO MAX"), "inner"),
    (hist("2026", f'Abertura {g("variável")}', "No iPhone 18 Pro, a câmera Fusion principal de 48 MP ajusta a abertura de ƒ/1.48 a ƒ/4.0",
          fp("iphone18pro", "iphone-18-pro/iphone18pro_burgundy.png", 500), "IPHONE 18 PRO"), "inner"),
    (lista(f'Sua próxima câmera {g("pode ser esta")}', ["Lacrados com 1 ano de garantia Apple", "Seminovos com 8 meses de garantia",
                                                         "Envio para todo o Brasil"],
           "Chame no WhatsApp, link da bio"), "last"),
])
story("2027-01-03", "foni_story_0830_historia_camera.jpg",
      page(hero(f'Como a câmera {g("do iPhone evoluiu")}', "2019, 2022, 2023 e 2026", CHAMADA.format("POST")), "story"))
story("2027-01-03", "foni_story_1930_quiz_camera.jpg",
      page(hero(f'Qual foi o primeiro iPhone com câmera {g(f"de 48{NB}MP?")}', "Responda o quiz abaixo") + ESPACO, "story"), "alto")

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
  const il=el.querySelector('.ilu'); if(il){const p=E(P(lt,0,.8)); il.style.opacity=.3+.7*p; il.style.transform=`translateY(${(1-p)*50}px)`;}};
CENA_FN.pagina=(el,lt,d,c)=>{
  const s=el.querySelector('.selp'); const p=EI(P(lt,0.5,0.95)); s.style.left=(6+p*228)+'px';
  el.querySelectorAll('.tb').forEach((t,i)=>{t.style.color=(i==1?p:1-p)>.5?'#000':'#F5F5F7';});
  const q=EI(P(lt,1.0,2.1)); el.querySelector('.pgc').style.transform=`scale(${1-0.56*q})`;
  el.querySelector('.barra').style.opacity=E(P(lt,1.7,2.1));
  el.querySelector('.pdf').style.opacity=E(P(lt,2.3,2.7));
  palavras(el.querySelector('.bloco'),lt,0.1);};
CENA_FN.wifi=(el,lt,d,c)=>{
  el.querySelectorAll('.onda').forEach((o,i)=>{const t0=0.2+i*0.5; const p=P(lt,t0,t0+0.8); o.style.opacity=(p>0&&p<1)?(1-p)*.8:0;
     o.style.transform=`translate(-50%,-50%) scale(${0.3+1.4*p})`;});
  const cd=el.querySelector('.cartao'); const a=E(P(lt,0.5,1.0)); cd.style.transform=`translateY(${(1-a)*320}px)`; cd.style.opacity=a;
  const bt=el.querySelector('.btn'); const k=P(lt,1.4,1.7); bt.style.transform=`scale(${1-0.08*Math.sin(k*Math.PI)})`;
  el.querySelectorAll('.pt').forEach((x,i)=>{x.style.opacity=P(lt,1.7+i*0.07,1.75+i*0.07);});
  el.querySelector('.ok').style.opacity=E(P(lt,2.4,2.8));
  palavras(el.querySelector('.bloco'),lt,0.1);};
"""


def moldura(left, top, w, h, r, conteudo, extra=""):
    return (f'<div style="position:absolute;left:{left}px;top:{top}px;width:{w}px;height:{h}px;border-radius:{r}px;background:#050505;'
            f'box-shadow:0 0 0 9px #1c1c1e,0 0 0 11px #3a3a3c,0 40px 120px rgba(0,0,0,.8);{extra}">'
            f'<div style="position:absolute;inset:16px;border-radius:{r - 16}px;overflow:hidden;background:#0b0c10">'
            f'<div style="position:absolute;left:50%;top:18px;width:130px;height:38px;margin-left:-65px;border-radius:19px;background:#000;z-index:3"></div>'
            f'{conteudo}</div></div>')


def tela_print(anim=True):
    """Editor de captura do iPhone: abas Tela / Página Completa; a página longa encolhe para caber inteira."""
    linhas = [f'<div style="height:22px;margin:22px 40px 0;border-radius:11px;background:#2c2c2e;width:{w}px"></div>'
                     for w in (340, 300, 360, 260, 330, 290, 350, 240, 320, 360, 280, 310, 340, 260, 300, 350, 230, 330, 290, 360, 270)]
    blocos = ('<div style="height:70px;margin:30px 40px 0;border-radius:14px;background:#30D158;opacity:.85"></div>'
              '<div style="height:260px;margin:30px 40px 0;border-radius:24px;background:linear-gradient(135deg,#3a4a7a,#7ea7d8)"></div>'
              + "".join(linhas[:10])
              + '<div style="height:200px;margin:30px 40px 0;border-radius:24px;background:linear-gradient(135deg,#6e2335,#e08a5a)"></div>'
              + "".join(linhas[10:])
              + '<div style="width:180px;height:180px;margin:40px auto 0;border-radius:18px;background:repeating-linear-gradient(90deg,#F5F5F7 0 14px,#0b0c10 14px 28px)"></div>')
    sel_l, esc, cor = (6, 1, ("#F5F5F7", "#000")) if not anim else (6, 0, ("#000", "#F5F5F7"))
    if not anim:
        sel_l, esc, cor = 234, .44, ("#F5F5F7", "#000")
    tabs = (f'<div style="position:absolute;left:32px;top:84px;width:460px;height:64px;border-radius:32px;background:#2c2c2e;z-index:2;left:22px">'
            f'<div class="selp" style="position:absolute;left:{sel_l}px;top:6px;width:220px;height:52px;border-radius:26px;background:#F5F5F7"></div>'
            f'<div class="tb" style="position:absolute;left:6px;top:6px;width:220px;height:52px;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:600;color:{cor[0] if not anim else "#000"}">Tela</div>'
            f'<div class="tb" style="position:absolute;left:234px;top:6px;width:220px;height:52px;display:flex;align-items:center;justify-content:center;font-size:22px;white-space:nowrap;font-weight:600;color:{cor[1] if not anim else "#F5F5F7"}">Página Completa</div></div>')
    pg = (f'<div style="position:absolute;left:0;right:0;top:170px;bottom:0;overflow:hidden">'
          f'<div class="pgc" style="transform-origin:50% 0;transform:scale({esc});background:#15161b;border-radius:20px;margin:0 16px;padding-bottom:40px">{blocos}</div></div>'
          f'<div class="barra" style="position:absolute;right:10px;top:190px;width:8px;height:340px;border-radius:4px;background:#8E8E93;opacity:{0 if anim else 1}"></div>')
    pdf = (f'<div class="pdf" style="position:absolute;left:50%;top:1745px;transform:translateX(-50%);padding:14px 30px;border-radius:30px;background:#30D158;'
           f'color:#000;font-size:26px;font-weight:700;white-space:nowrap;opacity:{0 if anim else 1};z-index:2">PDF em Arquivos</div>')
    return f'<div class="ilu">{moldura(270, 700, 540, 1000, 84, tabs + pg)}{pdf}</div>'


def tela_wifi(anim=True):
    """Seu iPhone mostra Compartilhar Senha; o iPhone da visita conecta sem digitar."""
    o = 0 if anim else 1
    meu = (f'<div class="cartao" style="position:absolute;left:14px;right:14px;bottom:14px;height:420px;border-radius:44px;background:#1c1c1e;opacity:{o}">'
           '<div style="text-align:center;margin-top:48px;font-size:28px;color:#A1A1A6">Senha do Wi-Fi</div>'
           '<div style="text-align:center;margin-top:16px;font-size:44px;font-weight:700">Casa</div>'
           '<div style="text-align:center;margin-top:14px;font-size:24px;color:#A1A1A6;padding:0 30px;line-height:1.3">Compartilhar com o iPhone da visita?</div>'
           '<div class="btn" style="margin:36px 18px 0;height:84px;border-radius:42px;background:#30D158;color:#000;font-size:25px;font-weight:700;white-space:nowrap;'
           'display:flex;align-items:center;justify-content:center">Compartilhar Senha</div></div>')
    pts = "".join(f'<span class="pt" style="opacity:{o}">&#9679;</span>' for _ in range(8))
    visita = ('<div style="position:absolute;left:0;right:0;top:120px;text-align:center;font-size:30px;color:#A1A1A6">Wi-Fi</div>'
              '<div style="position:absolute;left:24px;right:24px;top:200px;padding:26px 28px;border-radius:28px;background:#1c1c1e">'
              '<div style="font-size:34px;font-weight:600">Casa</div>'
              f'<div style="margin-top:22px;height:64px;border-radius:16px;background:#2c2c2e;padding:0 18px;font-size:26px;letter-spacing:4px;'
              f'display:flex;align-items:center;color:#F5F5F7">{pts}</div></div>'
              f'<div class="ok" style="position:absolute;left:0;right:0;top:470px;text-align:center;opacity:{o}">'
              '<div style="width:110px;height:110px;margin:0 auto;border-radius:50%;background:#30D158;color:#000;font-size:64px;font-weight:800;'
              'display:flex;align-items:center;justify-content:center">&#10003;</div>'
              '<div style="margin-top:20px;font-size:30px;font-weight:600">Conectado</div></div>')
    onda = "".join('<div class="onda" style="position:absolute;left:540px;top:1080px;width:300px;height:300px;border-radius:50%;'
                   'border:4px solid #30D158;opacity:0"></div>' for _ in range(3)) if anim else ""
    rot = lambda x, t: (f'<div style="position:absolute;left:{x}px;top:1560px;width:400px;text-align:center;font-size:26px;letter-spacing:5px;'
                        f'color:#8E8E93;font-weight:600">{t}</div>')
    return (f'<div class="ilu">{onda}{moldura(90, 760, 400, 760, 70, meu)}{moldura(590, 760, 400, 760, 70, visita)}'
            f'{rot(90, "SEU IPHONE")}{rot(590, "VISITA")}</div>')


def reels():
    os.makedirs(TMP, exist_ok=True); os.makedirs(REF, exist_ok=True)
    out = []

    def abre(tag, titulo_txt, uri=None, alt=900, top_img=780, extra="", sub=None, top_txt=300, mask=False):
        m = MASK if mask else ""
        img = (f'<img class="prod" src="{uri}" style="position:absolute;left:50%;top:{top_img}px;height:{alt}px;transform:translateX(-50%);{m}">'
               if uri else "")
        t = f'<div class="tag">{tag}</div>' if tag else ""
        sb = f'<div class="bloco" style="margin-top:26px">{palavras(sub, "peq")}</div>' if sub else ""
        return img + extra + f'<div class="txt" style="top:{top_txt}px">{t}<div class="bloco" style="margin-top:30px">{palavras(titulo_txt)}</div>{sb}</div>'

    def txt(t, top=260, sub=None):
        s = f'<div style="margin-top:22px">{palavras(sub, "peq")}</div>' if sub else ""
        return f'<div class="txt bloco" style="top:{top}px">{palavras(t)}{s}</div>'

    # SEG 28 — Apple Watch Series 12
    w12 = cal.foto_produto("watchs12", 860)
    anu = os.path.join(TMP, "watchs12.jpg"); anuncio("watchs12", anu)
    cenas = [dict(tipo="abre", dur=2.4, html=abre("PRODUTO DA SEMANA", "Metas de 2027|*no pulso*", w12, 860, 800, sub="Apple Watch Series 12", mask=True)),
             dict(tipo="produto", dur=2.6, sweep=True, html=cal.cena_produto(w12, "Pontuação do Sono|*para dormir melhor*", mask=True)),
             dict(tipo="produto", dur=2.6, sweep=True, html=cal.cena_produto(w12, f"Até 24{NB}horas|*de bateria*", mask=True)),
             dict(tipo="titulo", dur=2.6, sweep=True, html=cena_titulo("SAÚDE", [("Sensores que|*acompanham você*", ""),
                                                                            ("Frequência cardíaca, oxigênio|no sangue e temperatura|Notificação de apneia do sono", "peq")], top=720)),
             dict(tipo="anuncio", dur=2.8, sweep=True, nopush=True, z0=1.12, dy=70, html=cena_anuncio(anu)),
             dict(tipo="fim", dur=3.0, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-28", "foni_reel_0830_watch_s12.mp4", cenas))

    # TER 29 — VOCÊ SABIA? print da página completa
    cenas = [dict(tipo="abre", dur=2.4, html=abre("VOCÊ SABIA?", "Print da página|*inteira de uma vez*", extra=tela_print(False), top_txt=250)),
             dict(tipo="pagina", dur=3.4, sweep=True, html=tela_print(True) + txt("Não só o que|*aparece na tela*", 250)),
             dict(tipo="titulo", dur=3.0, sweep=True, html=cena_titulo("COMO FAZER", [("Tire o print|*no Safari e toque*|*em Página Completa*", "med"),
                                                                                 ("Botão lateral + aumentar volume", "peq")], top=680)),
             dict(tipo="titulo", dur=2.8, sweep=True, html=cena_titulo("SALVA EM PDF", [("Toque em OK|*e salve em Arquivos*", "med"),
                                                                                   ("Ótimo para reservas,|passagens e comprovantes", "peq")], top=720)),
             dict(tipo="fim", dur=3.0, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-29", "foni_reel_0830_vocesabia_pagina_completa.mp4", cenas))

    # QUI 31 — Ecossistema: compartilhar a senha do Wi-Fi
    cenas = [dict(tipo="abre", dur=2.4, html=abre("ECOSSISTEMA APPLE", "Visitas na virada?|*Wi-Fi sem*|*ditar a senha*", extra=tela_wifi(False), top_txt=250)),
             dict(tipo="wifi", dur=3.6, sweep=True, html=tela_wifi(True) + txt("Aproxime|*e toque em*|*Compartilhar Senha*", 250)),
             dict(tipo="titulo", dur=2.8, sweep=True, html=cena_titulo("FUNCIONA ENTRE", [("iPhone, iPad|*e Mac*", ""),
                                                                                     ("Wi-Fi e Bluetooth ligados e um nos Contatos do outro", "peq")], top=720)),
             dict(tipo="titulo", dur=3.0, sweep=True, html=cena_titulo("COMO FAZER", [("A visita toca na rede,|*você toca em Compartilhar Senha*", "med"),
                                                                                 ("Seu iPhone desbloqueado|e conectado à rede", "peq")], top=700)),
             dict(tipo="fim", dur=3.0, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-31", "foni_reel_0830_ecossistema_wifi.mp4", cenas))

    # SÁB 02 — Lifestyle: férias com o iPad
    ip = cal.foto_produto("ipad11", 760)
    cenas = [dict(tipo="abre", dur=2.4, html=abre("LIFESTYLE", "Férias com o iPad|*a tela grande*|*da viagem*", ip, 760, 860)),
             dict(tipo="produto", dur=2.6, sweep=True, html=cal.cena_produto(ip, "Tela de 11 polegadas|*Liquid Retina*", alt=760, top_img=420)),
             dict(tipo="produto", dur=2.6, sweep=True, html=cal.cena_produto(ip, f"Até 10{NB}horas|*de bateria*|*vendo vídeos*", alt=760, top_img=420)),
             dict(tipo="titulo", dur=2.8, sweep=True, html=cena_titulo("DESENHE E ANOTE", [("Desenhos e roteiros|*da viagem*", ""),
                                                                                       ("Com o Apple Pencil (USB-C),|vendido separadamente", "peq")], top=740)),
             dict(tipo="fim", dur=3.0, sweep=True, html=cena_fim(FIM, txt_top=760))]
    for c in cenas:  # a foto oficial deixa aparecer uma lasca do iPad rosa na borda esquerda: recorta 2%
        c["html"] = c["html"].replace("transform:translateX(-50%);", "transform:translateX(-50%);clip-path:inset(0 0 0 2%);")
    out.append(("2027-01-02", "foni_reel_0830_lifestyle_ipad_ferias.mp4", cenas))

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
    # SEX 01: Escolha da Semana = Reel do iPhone 17 Pro Max feito para 25/12 (não chegou a ser publicado), mesmo preço e ficha
    if not so or "2027-01-01" in so:
        os.makedirs(os.path.join(ROOT, "posts", "2027-01-01"), exist_ok=True)
        for s in (".mp4", "_capa.jpg"):
            shutil.copy(os.path.join(ROOT, "posts", "2026-12-25", "foni_reel_0830_escolha_iphone17promax" + s),
                        os.path.join(ROOT, "posts", "2027-01-01", "foni_reel_0830_escolha_iphone17promax" + s))


async def estaticas():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = {"feed": await b.new_page(viewport={"width": 1080, "height": 1350}),
              "story": await b.new_page(viewport={"width": 1080, "height": 1920})}
        for d, nome, fmt, html in P:
            os.makedirs(os.path.join(ROOT, "posts", d), exist_ok=True)
            html = html.replace("</head>", "<style>h1,.bd,.cta,.note{text-wrap:balance}</style></head>", 1)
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
    qual = sys.argv[1:] or ["estaticas", "reels"]
    if "estaticas" in qual:
        asyncio.run(estaticas())
    if "reels" in qual:
        reels()
    shutil.rmtree(TMP, ignore_errors=True)
