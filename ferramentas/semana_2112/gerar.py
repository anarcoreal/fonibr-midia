"""Semana 21 a 27/12/2026 (calendário fixo de 07/12; regra de 15/12: conteúdo do feed completo no story às 08h30).
seg 21 Produto: Reel iPhone 18 Pro Max · ter 22 VOCÊ SABIA?: Reel Perguntar Motivo da Ligação
qua 23 QUAL APPLE: carrossel Apple Watch SE 3 x Series 12 · qui 24 Ecossistema: Reel Álbum Compartilhado (fotos da ceia)
sex 25 ESCOLHA DA SEMANA: Reel iPhone 17 Pro Max · sáb 26 Lifestyle: Reel fogos de Réveillon com Longa Exposição
dom 27 História: carrossel do Macintosh ao chip M5
Ajuste da análise de 20/12: retenção de 2 a 4 s -> benefício escrito já no primeiro quadro e ilustração animada logo na 2ª cena.
Uso: python3 ferramentas/semana_2112/gerar.py [estaticas|reels]   (SO=2026-12-21,... filtra Reels)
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
SCR = os.environ.get("SCR", "/tmp/claude-0/-home-claude-fonibr-midia/3fd28d72-afdf-5b8e-85a3-48a5def7c217/scratchpad")
REF, TMP = os.path.join(SCR, "ref_2112"), os.path.join(SCR, "tmp_2112")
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
    for u in (" mm", " horas", " nits", " min", " GB"):
        x = x.replace(u, NB + u.strip())
    return x


def comp(tit, a, b, la="APPLE WATCH SE 3", lb="APPLE WATCH SERIES 12"):
    return (f'{CMP}<h1>{titulo(tit)}</h1><div class="cmp"><div><span>{la}</span><b>{nb(a)}</b></div>'
            f'<div><span class="v">{lb}</span><b>{nb(b)}</b></div></div>')


# ====================================================================== estáticas
# SEG 21
story("2026-12-21", "foni_story_0830_iphone18promax.jpg",
      page(hero(f'iPhone 18 Pro Max, {g("o mais avançado")}', "Chip A20 Pro, câmera com abertura variável e até 43 horas de vídeo", CHAMADA.format("REEL")), "story"))
story("2026-12-21", "foni_story_1930_enquete_18promax.jpg",
      page(hero(f'O que pesa mais {g("na sua escolha?")}', "Vote abaixo: câmera, bateria ou desempenho") + ESPACO, "story"), "alto")
# TER 22
story("2026-12-22", "foni_story_0830_motivo_ligacao.jpg",
      page(hero(f'Seu iPhone filtra {g("ligações desconhecidas")}', "Ele pergunta quem é e o motivo antes de tocar", CHAMADA.format("REEL")), "story"))
story("2026-12-22", "foni_story_1930_quiz_ligacao.jpg",
      page(hero(f'Em que app dos Ajustes {g("fica esse filtro?")}', "Responda o quiz abaixo") + ESPACO, "story"), "alto")
# QUA 23
wse = cal.foto_produto("watchse3", 540); w12 = cal.foto_produto("watchs12", 540)
carrossel("2026-12-23", "foni_0830_watch_se3_x_s12", [
    ('<div class="eb g" style="letter-spacing:6px;font-size:28px">QUAL APPLE COMBINA COM VOCÊ?</div>'
     + hero(f'Apple Watch SE 3 {g("ou Series 12?")}', "As diferenças que importam na hora de escolher")
     + fotos_capa(wse, w12, "SE 3", "SERIES 12", MASK), "cover"),
    (comp("Tela", "Retina Sempre Ativa, até 1.000 nits de brilho", "Retina Sempre Ativa, até 2.000 nits de brilho"), "inner"),
    (comp("Bateria e recarga", "Até 18 horas; 80% em cerca de 45 min", "Até 24 horas; 80% em cerca de 30 min"), "inner"),
    (comp("Saúde", "Sensor de temperatura, Pontuação do Sono e alerta de apneia do sono",
          "Tudo isso, mais sensor elétrico de frequência cardíaca e de oxigênio no sangue"), "inner"),
    (comp("Tamanhos", "40 mm ou 44 mm", "42 mm ou 46 mm"), "inner"),
    (f'<h1>{titulo("Qual " + g("combina com você?"))}</h1>'
     + fotos_final([(cal.foto_produto("watchse3", 380), "SE 3", "Treino, sono e notificações no pulso"),
                    (cal.foto_produto("watchs12", 380), "Series 12", "Tela mais brilhante e mais sensores")],
                   "Lacrados com 1 ano de garantia Apple. Chame no WhatsApp, link da bio", MASK), "last"),
])
story("2026-12-23", "foni_story_0830_watch_se3_x_s12.jpg",
      page(hero(f'Apple Watch SE 3 {g("ou Series 12?")}', "Tela, bateria, saúde e tamanhos lado a lado", CHAMADA.format("POST")), "story"))
story("2026-12-23", "foni_story_1930_enquete_watch.jpg",
      page(hero(f'Qual você {g("escolheria?")}', "Vote abaixo: SE 3 ou Series 12") + ESPACO, "story"), "alto")
# QUI 24
story("2026-12-24", "foni_story_0830_album_ceia.jpg",
      page(hero(f'As fotos da ceia {g("em um álbum só")}', "iPhone, iPad e Mac juntos no Natal", CHAMADA.format("REEL")), "story"))
story("2026-12-24", "foni_story_1930_enquete_ceia.jpg",
      page(hero(f'Quem tira as fotos {g("na sua ceia?")}', "Vote abaixo: eu ou outra pessoa") + ESPACO, "story"), "alto")
# SEX 25
story("2026-12-25", "foni_story_0830_escolha.jpg",
      page(hero(f'Escolha da semana: {g("iPhone 17 Pro Max")}', "Lacrado, 256 GB, com 1 ano de garantia Apple", CHAMADA.format("REEL")), "story"))
story("2026-12-25", "foni_story_1930_caixinha_natal.jpg",
      page(hero(f'Qual Apple você {g("ganhou ou quer ganhar?")}', "Conta pra gente na caixinha abaixo") + ESPACO, "story"), "alto")
# SÁB 26
story("2026-12-26", "foni_story_0830_fogos.jpg",
      page(hero(f'Fogos de Réveillon {g("com o iPhone")}', "O efeito que transforma fogos em rastros de luz", CHAMADA.format("REEL")), "story"))
story("2026-12-26", "foni_story_1930_quiz_fogos.jpg",
      page(hero(f'Qual efeito cria {g("rastros de luz?")}', "Dica: está nas Live Photos. Responda o quiz abaixo") + ESPACO, "story"), "alto")
# DOM 27
carrossel("2026-12-27", "foni_0830_historia_mac", [
    ('<div class="eb g" style="letter-spacing:6px;font-size:28px">HISTÓRIA APPLE</div>'
     + hero(f'Do Macintosh {g("ao chip M5")}', "Quatro momentos que mudaram o computador"), "cover"),
    (item("1984", f'Chega o {g("Macintosh")}', "Em 24 de janeiro de 1984: janelas, ícones e mouse no lugar de comandos digitados",
          "O computador ficou fácil para quem nunca tinha usado um"), "inner"),
    (item("2008", f'Chega o {g("MacBook Air")}', f"Em 15 de janeiro de 2008: 0,4{NB}cm na parte mais fina",
          "Apresentado como o notebook mais fino do mundo"), "inner"),
    (item("2020", f'Chega o {g("chip M1")}', "Em novembro de 2020, o primeiro chip da Apple feito para o Mac",
          "Mais desempenho e mais bateria nos notebooks"), "inner"),
    (item("2026", f'MacBook Air {g("com M5")}', f"Até 18{NB}horas de bateria e 512{NB}GB de armazenamento já no modelo de entrada",
          "Em 13 e 15 polegadas"), "inner"),
    (lista(f'O próximo Mac {g("pode ser o seu")}', ["MacBook lacrados com 1 ano de garantia Apple", "Envio para todo o Brasil",
                                                     "Estamos no Reclame Aqui, pode conferir"],
           "Pergunte pelo MacBook no WhatsApp, link da bio"), "last"),
])
story("2026-12-27", "foni_story_0830_historia_mac.jpg",
      page(hero(f'Do Macintosh {g("ao chip M5")}', "1984, 2008, 2020 e 2026", CHAMADA.format("POST")), "story"))
story("2026-12-27", "foni_story_1930_quiz_mac.jpg",
      page(hero(f'Em que ano chegou {g("o primeiro Macintosh?")}', "Responda o quiz abaixo") + ESPACO, "story"), "alto")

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
CENA_FN.ligacao=(el,lt,d,c)=>{
  el.querySelectorAll('.bal').forEach((b,i)=>{const t0=0.35+i*0.75; const p=E(P(lt,t0,t0+0.45));
    b.style.opacity=p; b.style.transform=`translateY(${(1-p)*40}px)`;});
  el.querySelectorAll('.bt').forEach(b=>{b.style.opacity=E(P(lt,1.9,2.3));});
  const pulso=el.querySelector('.pulso'); const k=(lt*1.4)%1; pulso.style.opacity=(1-k)*.7; pulso.style.transform=`translate(-50%,-50%) scale(${0.8+0.7*k})`;
  palavras(el.querySelector('.bloco'),lt,0.1);};
CENA_FN.sync=(el,lt,d,c)=>{
  el.querySelectorAll('.ft').forEach(f=>{const t0=0.3+(+f.dataset.k)*0.22; const p=E(P(lt,t0,t0+0.35));
    f.style.opacity=p; f.style.transform=`scale(${0.6+0.4*p})`;});
  el.querySelectorAll('.onda').forEach((o,i)=>{const t0=0.25+i*0.66; const p=P(lt,t0,t0+0.7); o.style.opacity=(p>0&&p<1)?(1-p)*.8:0;
     o.style.transform=`translate(-50%,-50%) scale(${0.3+1.5*p})`;});
  palavras(el.querySelector('.bloco'),lt,0.1);};
CENA_FN.fogos=(el,lt,d,c)=>{
  el.querySelectorAll('.fg').forEach(f=>{const t0=+f.dataset.t; const p=P(lt,t0,t0+1.8);
    f.querySelectorAll('.fa').forEach(a=>{const r=E(p)*(+a.dataset.r); const an=+a.dataset.a;
      a.style.transform=`translate(${Math.cos(an)*r}px,${Math.sin(an)*r+p*p*40}px)`; a.style.opacity=(p>0&&p<1)?(1-p*p):0;});});
  palavras(el.querySelector('.bloco'),lt,0.1);};
CENA_FN.longa=(el,lt,d,c)=>{
  el.querySelectorAll('.tr').forEach((pth,i)=>{const L=pth.getTotalLength(); pth.style.strokeDasharray=L;
    pth.style.strokeDashoffset=L*(1-E(P(lt,0.2+(i%6)*0.05,1.5+(i%6)*0.05)));});
  const sel=el.querySelector('.sel'); if(sel){sel.style.opacity=E(P(lt,0.1,0.5));}
  palavras(el.querySelector('.bloco'),lt,0.1);};
"""


def tela_ligacao(anim=True):
    """iPhone de frente recebendo ligação de número desconhecido, com a transcrição da triagem."""
    cls = (lambda c: c) if anim else (lambda c: c + "0")
    bal = lambda t, quem, cor, al: (f'<div class="{cls("bal")}" style="margin-top:22px;{al};max-width:470px;padding:22px 28px;border-radius:30px;'
                                    f'background:{cor};font-size:30px;line-height:1.3;color:#F5F5F7"><b style="display:block;font-size:22px;'
                                    f'letter-spacing:2px;color:#A1A1A6;font-weight:600">{quem}</b>{t}</div>')
    return ('<div class="ilu" style="position:absolute;left:50%;top:700px;width:540px;height:1000px;margin-left:-270px;border-radius:84px;'
            'background:#050505;box-shadow:0 0 0 10px #1c1c1e,0 0 0 12px #3a3a3c,0 40px 120px rgba(0,0,0,.8)">'
            '<div style="position:absolute;inset:18px;border-radius:68px;overflow:hidden;background:linear-gradient(180deg,#1b2433,#07090d)">'
            '<div style="position:absolute;left:50%;top:22px;width:150px;height:44px;margin-left:-75px;border-radius:22px;background:#000"></div>'
            '<div style="position:absolute;left:0;right:0;top:120px;text-align:center">'
            '<div style="font-size:28px;color:#A1A1A6">Ligação de</div>'
            '<div style="font-size:46px;font-weight:600;margin-top:6px">Número desconhecido</div></div>'
            f'<div class="{cls("pulso")}" style="position:absolute;left:50%;top:330px;width:120px;height:120px;border-radius:50%;border:4px solid #30D158;opacity:0"></div>'
            '<div style="position:absolute;left:50%;top:330px;width:76px;height:76px;margin:-38px;border-radius:50%;background:#30D158"></div>'
            '<div style="position:absolute;left:34px;right:34px;top:420px;display:flex;flex-direction:column">'
            + bal("Olá. Quem está ligando e qual o motivo da ligação?", "IPHONE", "#2c2c2e", "align-self:flex-start")
            + bal("Oi, é a Ana, da escola do Pedro.", "QUEM LIGA", "#1f4d2e", "align-self:flex-end")
            + '</div>'
            f'<div class="{cls("bt")}" style="position:absolute;left:70px;bottom:70px;width:150px;height:76px;border-radius:38px;background:#FF453A;'
            'font-size:26px;font-weight:600;display:flex;align-items:center;justify-content:center">Recusar</div>'
            f'<div class="{cls("bt")}" style="position:absolute;right:70px;bottom:70px;width:150px;height:76px;border-radius:38px;background:#30D158;'
            'font-size:26px;font-weight:600;display:flex;align-items:center;justify-content:center;color:#000">Atender</div>'
            '</div></div>')


def aparelhos(anim=True):
    """iPhone, iPad e Mac com a mesma grade de fotos (Álbum Compartilhado)."""
    import random
    random.seed(24)
    cores = ["#ffb347", "#ff6b6b", "#7ad7ff", "#9dff9a", "#ffd27a", "#c49bff", "#ff8fb1", "#6fe3c8", "#f5e6a8"]
    seq = [random.choice(cores) for _ in range(9)]
    ft = "ft" if anim else "ft0"

    def grade(n_col, tam, gap):
        return ('<div style="display:grid;grid-template-columns:repeat({0},{1}px);gap:{2}px">'.format(n_col, tam, gap)
                + "".join(f'<div class="{ft}" data-k="{i}" style="width:{tam}px;height:{tam}px;border-radius:{tam // 8}px;'
                          f'background:radial-gradient(circle at 35% 30%,#fff8 0,{c} 45%,#0a0a0a 140%);opacity:{0 if anim else 1}"></div>'
                          for i, c in enumerate(seq)) + '</div>')
    mac = ('<div style="position:absolute;left:70px;top:620px;width:620px;height:400px;border-radius:24px;background:#050505;'
           'box-shadow:0 0 0 9px #1c1c1e,0 0 0 11px #3a3a3c"><div style="position:absolute;inset:20px;border-radius:10px;background:#101114;'
           'display:flex;align-items:center;justify-content:center">' + grade(3, 104, 12) + '</div>'
           '<div style="position:absolute;left:-46px;right:-46px;bottom:-36px;height:24px;border-radius:0 0 30px 30px;background:linear-gradient(#3a3a3c,#1c1c1e)"></div></div>')
    ipad = ('<div style="position:absolute;left:600px;top:930px;width:400px;height:530px;border-radius:40px;background:#050505;'
            'box-shadow:0 0 0 9px #1c1c1e,0 0 0 11px #3a3a3c"><div style="position:absolute;inset:22px;border-radius:22px;background:#101114;'
            'display:flex;align-items:center;justify-content:center">' + grade(3, 98, 12) + '</div></div>')
    fone = ('<div style="position:absolute;left:170px;top:1100px;width:270px;height:540px;border-radius:50px;background:#050505;'
            'box-shadow:0 0 0 8px #1c1c1e,0 0 0 10px #3a3a3c"><div style="position:absolute;inset:14px;border-radius:38px;background:#101114;'
            'display:flex;align-items:center;justify-content:center">' + grade(3, 66, 8) + '</div></div>')
    onda = "".join('<div class="onda" style="position:absolute;left:540px;top:1080px;width:420px;height:420px;border-radius:50%;'
                   'border:4px solid #30D158;opacity:0"></div>' for _ in range(3)) if anim else ""
    return f'<div class="ilu">{onda}{mac}{ipad}{fone}</div>'


def fogos(anim=True, top=560, alt=820):
    import random, math
    random.seed(31)
    cores = ["#ffd27a", "#ff6b6b", "#7ad7ff", "#9dff9a", "#ffffff", "#ff9ad5"]
    out = ""
    for k, (cx, cy, t0) in enumerate([(300, 260, 0.0), (720, 200, 0.35), (520, 470, 0.7), (240, 560, 1.05), (820, 520, 1.4)]):
        cor = cores[k % len(cores)]
        fa = ""
        for i in range(22):
            a = i / 22 * 2 * math.pi; r = random.randint(130, 200)
            if anim:
                fa += (f'<div class="fa" data-a="{a:.3f}" data-r="{r}" style="position:absolute;left:0;top:0;width:12px;height:12px;margin:-6px;'
                       f'border-radius:50%;background:{cor};box-shadow:0 0 18px {cor};opacity:0"></div>')
            else:
                fa += (f'<div style="position:absolute;left:{math.cos(a) * r * .8:.0f}px;top:{math.sin(a) * r * .8:.0f}px;width:12px;height:12px;margin:-6px;'
                       f'border-radius:50%;background:{cor};box-shadow:0 0 18px {cor}"></div>')
        out += f'<div class="fg" data-t="{t0}" style="position:absolute;left:{cx}px;top:{cy}px">{fa}</div>'
    return (f'<div class="ilu" style="position:absolute;left:60px;top:{top}px;width:960px;height:{alt}px;border-radius:30px;overflow:hidden;'
            f'box-shadow:0 0 0 3px #2c2c2e;background:radial-gradient(ellipse at 50% 120%,#1a2340,#05060a 70%)">{out}'
            '<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(transparent,#000)"></div></div>')


def rastros(top=560, alt=820):
    import random, math
    random.seed(32)
    cores = ["#ffd27a", "#ff6b6b", "#7ad7ff", "#9dff9a", "#ffffff", "#ff9ad5"]
    ps = ""
    for k, (cx, cy) in enumerate([(300, 260), (720, 220), (520, 470), (240, 560), (800, 540)]):
        cor = cores[k % len(cores)]
        for i in range(16):
            a = i / 16 * 2 * math.pi + k; r = random.randint(150, 230)
            x2, y2 = cx + math.cos(a) * r, cy + math.sin(a) * r + 60
            mx, my = cx + math.cos(a) * r * .6, cy + math.sin(a) * r * .6 - 10
            ps += (f'<path class="tr" d="M{cx} {cy} Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}" stroke="{cor}" stroke-width="4" fill="none" '
                   f'stroke-linecap="round" style="filter:drop-shadow(0 0 8px {cor})"/>')
    sel = ('<div class="sel" style="position:absolute;left:40px;top:40px;display:flex;gap:14px;font-size:28px;font-weight:600">'
           '<span style="padding:10px 20px;border-radius:24px;background:rgba(255,255,255,.12)">Loop</span>'
           '<span style="padding:10px 20px;border-radius:24px;background:rgba(255,255,255,.12)">Rebater</span>'
           '<span style="padding:10px 20px;border-radius:24px;background:#FFD60A;color:#000">Longa Exposição</span></div>')
    return (f'<div style="position:absolute;left:60px;top:{top}px;width:960px;height:{alt}px;border-radius:30px;overflow:hidden;'
            f'box-shadow:0 0 0 3px #2c2c2e;background:radial-gradient(ellipse at 50% 120%,#1a2340,#05060a 70%)">'
            f'<svg width="960" height="{alt}" style="position:absolute;left:0;top:0">{ps}</svg>{sel}'
            '<div style="position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(transparent,#000)"></div></div>')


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

    # SEG 21 — iPhone 18 Pro Max
    i18 = cal.foto_produto("iphone18promax", 900)
    anu = os.path.join(TMP, "iphone18promax.jpg"); anuncio("iphone18promax", anu)
    cenas = [dict(tipo="abre", dur=2.4, html=abre("PRODUTO DA SEMANA", "iPhone 18 Pro Max|*o mais avançado*", i18, 900, 760)),
             dict(tipo="produto", dur=2.7, sweep=True, html=cal.cena_produto(i18, f"Chip A20 Pro|*resfriado por evaporação*")),
             dict(tipo="produto", dur=2.7, sweep=True, html=cal.cena_produto(i18, f"Câmera Fusion de 48{NB}MP|*com abertura variável*")),
             dict(tipo="titulo", dur=2.7, sweep=True, html=cena_titulo("BATERIA", [(f"Até 43{NB}horas|*de vídeo*", ""),
                                                                                (f"6{NB}horas a mais que no iPhone 17 Pro Max", "peq")], top=760)),
             dict(tipo="anuncio", dur=2.8, sweep=True, nopush=True, z0=1.12, dy=70, html=cena_anuncio(anu)),
             dict(tipo="fim", dur=3.3, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-21", "foni_reel_0830_iphone18promax.mp4", cenas))

    # TER 22 — VOCÊ SABIA? Perguntar Motivo da Ligação
    cenas = [dict(tipo="abre", dur=2.4, html=abre("VOCÊ SABIA?", "Seu iPhone filtra|*ligações*|*desconhecidas*", extra=tela_ligacao(False), top_txt=250)),
             dict(tipo="ligacao", dur=3.4, sweep=True, html=tela_ligacao(True) + txt("Pergunta quem é|*e o motivo*", 250)),
             dict(tipo="titulo", dur=2.6, sweep=True, html=cena_titulo("VOCÊ DECIDE", [("Leu a resposta?|*Atende ou recusa*", ""),
                                                                                  ("Vale para números que não estão nos seus contatos", "peq")], top=740)),
             dict(tipo="titulo", dur=3.6, sweep=True, html=cena_titulo("COMO ATIVAR", [("Ajustes|*Apps*|*Telefone*|*Filtrar Números Desconhecidos*", "med"),
                                                                                  ("Escolha Perguntar Motivo da Ligação", "peq")], top=600)),
             dict(tipo="fim", dur=3.3, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-22", "foni_reel_0830_vocesabia_motivo_ligacao.mp4", cenas))

    # QUI 24 — Ecossistema: Álbum Compartilhado
    cenas = [dict(tipo="abre", dur=2.4, html=abre("ECOSSISTEMA APPLE", "As fotos da ceia|*em um álbum só*", extra=aparelhos(False), top_txt=250)),
             dict(tipo="sync", dur=3.4, sweep=True, html=aparelhos(True) + txt("Todos adicionam,|*todos veem*", 250)),
             dict(tipo="titulo", dur=2.8, sweep=True, html=cena_titulo("ÁLBUM COMPARTILHADO", [("iPhone, iPad,|*Mac e Apple TV*", ""),
                                                                                         (f"Até 100{NB}pessoas por álbum,|com fotos, vídeos e comentários", "peq")], top=720)),
             dict(tipo="titulo", dur=3.2, sweep=True, html=cena_titulo("COMO FAZER", [("No app Fotos,|*crie um álbum compartilhado*", "med"),
                                                                                 ("Convide a família e cada um|adiciona as próprias fotos", "peq")], top=720)),
             dict(tipo="fim", dur=3.3, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-24", "foni_reel_0830_ecossistema_album_ceia.mp4", cenas))

    # SEX 25 — ESCOLHA DA SEMANA: iPhone 17 Pro Max
    i17 = cal.foto_produto("iphone17promax", 900)
    anu = os.path.join(TMP, "iphone17promax.jpg"); anuncio("iphone17promax", anu)
    cenas = [dict(tipo="abre", dur=2.4, html=abre("ESCOLHA DA SEMANA", "iPhone 17 Pro Max|*lacrado*", i17, 900, 760, sub=f"256{NB}GB, 1 ano de garantia Apple")),
             dict(tipo="produto", dur=2.8, sweep=True, html=cal.cena_produto(i17, f"Tela de 6,9&quot;|*ProMotion*|*até 120{NB}Hz*")),
             dict(tipo="produto", dur=2.8, sweep=True, html=cal.cena_produto(i17, f"Três câmeras|*Fusion de 48{NB}MP*")),
             dict(tipo="anuncio", dur=2.9, sweep=True, nopush=True, z0=1.12, dy=70, html=cena_anuncio(anu)),
             dict(tipo="fim", dur=3.3, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-25", "foni_reel_0830_escolha_iphone17promax.mp4", cenas))

    # SÁB 26 — Lifestyle: fogos de Réveillon com Longa Exposição
    cenas = [dict(tipo="abre", dur=2.4, html=abre("LIFESTYLE", "Fogos de Réveillon|*com o iPhone*", extra=rastros(700, 760), top_txt=250)),
             dict(tipo="fogos", dur=3.2, sweep=True, html=fogos(True, 560, 760) + txt("Fotografe em|*Live Photo*", 1380, "Apoie o iPhone para ele ficar firme")),
             dict(tipo="longa", dur=3.4, sweep=True, html=rastros(560, 760) + txt("Toque em Live|*e escolha*|*Longa Exposição*", 1360)),
             dict(tipo="titulo", dur=2.8, sweep=True, html=cena_titulo("RESULTADO", [("Rastros de luz|*em vez de pontos*", ""),
                                                                                ("Abra a foto, toque em Live|no alto da tela e escolha o efeito", "peq")], top=720)),
             dict(tipo="fim", dur=3.3, sweep=True, html=cena_fim(FIM, txt_top=760))]
    out.append(("2026-12-26", "foni_reel_0830_lifestyle_fogos.mp4", cenas))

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
