"""Pauta de 30/11 a 06/12/2026 (aprovada em 30/11): peças de texto, vitrine e Reel.
A sessão que montou a pauta não conseguiu enviar ao GitHub; refeitas aqui pelos nomes e legendas dos agendamentos.
Anúncios de produto com foto: anuncios.py (padrão oficial de 25/11). CTA de venda sempre para o WhatsApp (link da bio).
Uso: python3 gerar.py [--reel]
"""
import os, sys, asyncio
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "campanha_1ano"))
from playwright.async_api import async_playwright
from pecas import page, hero, one, lista, titulo, ROOT
from dados import brl
import reels

G = '<span class="g">{}</span>'.format
WA = "CHAME NO WHATSAPP, LINK DA BIO &rarr;"
ESPACO = '<div style="height:330px"></div>'  # área livre para figurinha (enquete / perguntas)
MEIO = 'class="blk" style="top:50%;transform:translateY(-50%)"'
POS = {"alto": 'class="blk" style="top:470px"', "baixo": 'class="blk" style="bottom:470px"', "meio": MEIO}
BIG = ("<style>.rows div{font-size:44px;padding:28px 0}.bd{font-size:40px}.cta{font-size:40px}"
       ".por{font-size:220px}.de{margin-top:40px}.spec{font-size:40px}.cores{font-size:32px}.perks{font-size:34px}</style>")
P = []


def st(html, pos="meio"):
    return html.replace(MEIO, POS[pos]).replace("</head>", BIG + "</head>")


def add(d, nome, fmt, html):
    P.append((d, nome, fmt, html))


def modelo(m, g, b, c, preco):
    return (f'<h1>{m}</h1><div class="spec">{g} · Bateria {b}</div><div class="cores">{c}</div>'
            f'<div class="de">À vista</div><div class="por">{brl(preco)}</div>'
            f'<div class="perks">8 meses de garantia</div>')


# ---------------------------------------------------------------- 01/12
add("2026-12-01", "foni_story_18h_garantia.jpg", "story",
    st(page(hero(f'8 meses de garantia. {G("A lei exige 90 dias")}',
                 "Todo seminovo da Foni BR sai com termo de garantia digital", WA), "story"), "alto"))

# ---------------------------------------------------------------- 02/12
add("2026-12-02", "foni_story_12h_curiosidade_i.jpg", "story",
    st(page(hero(f'O "i" do iPhone {G("vem do iMac")}',
                 "Em 1998 a Apple explicou: internet, individual, instruir, informar e inspirar"), "story"), "baixo"))
add("2026-12-02", "foni_story_18h_enquete_14pro_15.jpg", "story",
    st(page(hero(f'14 Pro {G("ou 15?")}', "Vote abaixo. Quem votar recebe o preço no direct") + ESPACO, "story"), "alto"))

# ---------------------------------------------------------------- 03/12
add("2026-12-03", "foni_story_12h_reel_checklist.jpg", "story",
    st(page(hero(f'Vai comprar seminovo? {G("Confira 4 coisas")}', "Saúde da bateria, peças, conta do dono anterior e garantia",
                 "TOQUE NO PERFIL PARA VER O REEL &rarr;"), "story"), "meio"))
add("2026-12-03", "foni_story_18h_loja_de_verdade.jpg", "story",
    st(page(lista(f'Loja de verdade. {G("Pode conferir")}',
                  ["CNPJ 69.207.688/0001-81", "Estamos no Reclame Aqui", "8 meses de garantia nos seminovos"]),
            "story", kind="inner"), "baixo"))

# ---------------------------------------------------------------- 04/12
add("2026-12-04", "foni_story_12h_foni_upgrade.jpg", "story",
    st(page(hero(f'Seu iPhone {G("vira crédito")}',
                 "Com o Foni Upgrade, a gente recompra o aparelho comprado aqui em até 12 meses, como crédito para o próximo", WA),
            "story"), "alto"))
add("2026-12-04", "foni_story_18h_como_comprar.jpg", "story",
    st(page(lista(f'Como comprar {G("na Foni BR")}',
                  ["1. Chame no WhatsApp", "2. Escolha o seu iPhone", "3. Receba em todo o Brasil"], "Link na bio"),
            "story", kind="inner"), "meio"))

# ---------------------------------------------------------------- 05/12
VIT = [("iPhone 14", "128 GB", "100%", "Preto, Branco, Lilás e Azul", 2850),
       ("iPhone 15", "128 GB", "85%+", "Preto e Azul", 3450),
       ("iPhone 14 Pro", "128 GB", "85%+", "Prata e Dourado", 3590),
       ("iPhone 14 Pro Max", "256 GB", "90%", "Preto e Roxo", 4120),
       ("iPhone 15 Pro", "128 GB", "90%", "Titânio Natural", 4170),
       ("iPhone 15 Pro Max", "256 GB", "90%+", "Titânio Natural", 4700)]
n = len(VIT) + 2
vit = [page(one(f'Seminovos com {G("8 meses de garantia")}', "A lei exige só 90 dias. Arraste para ver os preços"),
            "feed", pg=f"01/{n:02d}", swipe=True)]
vit += [page(modelo(*r), "feed", pg=f"{i:02d}/{n:02d}") for i, r in enumerate(VIT, 2)]
vit.append(page(lista(f'Loja de verdade, {G("preço justo")}',
                      ["FONI BR LTDA, CNPJ 69.207.688/0001-81", "Saúde da bateria informada", "Envio para todo o Brasil"],
                      "Consulte cores no WhatsApp, link da bio"), "feed", pg=f"{n:02d}/{n:02d}"))
for i, h in enumerate(vit, 1):
    add("2026-12-05", f"foni_12h_vitrine_seminovos_{i:02d}.jpg", "feed", h)
add("2026-12-05", "foni_story_12h_vitrine.jpg", "story",
    st(page(lista(f'Seminovos a partir de {G("R$ 2.850")}',
                  ["iPhone 14 · R$ 2.850", "iPhone 15 · R$ 3.450", "iPhone 15 Pro · R$ 4.170", "iPhone 15 Pro Max · R$ 4.700"],
                  "Veja todos no post"), "story", kind="inner"), "alto"))
add("2026-12-05", "foni_story_18h_curiosidade_siri.jpg", "story",
    st(page(hero(f'A Siri estreou {G("no iPhone 4S")}', "Foi em outubro de 2011. Antes, era um app independente na App Store"),
            "story"), "baixo"))

# ---------------------------------------------------------------- 06/12 (sábado: conteúdo curto)
add("2026-12-06", "foni_story_12h_dica_bateria.jpg", "story",
    st(page(hero(f'Bateria dura mais {G("sem calor")}',
                 "Evite carregar no sol ou embaixo do travesseiro. Ajustes > Bateria mostra a saúde dela"), "story"), "meio"))
add("2026-12-06", "foni_story_18h_caixinha.jpg", "story",
    st(page(hero(f'Qual iPhone {G("você procura?")}', "Pergunte abaixo. A gente responde com o preço") + ESPACO, "story"), "alto"))


def reel_checklist():
    def h(t, s=""):
        return f'<div class="h">{titulo(t)}</div>' + (f'<div class="sub">{s}</div>' if s else "")
    return [
        (h(f'Vai comprar iPhone {G("seminovo?")}', "Confira 4 coisas antes de pagar"), 2.8),
        (h(f'1. Saúde {G("da bateria")}', "Ajustes > Bateria. Abaixo de 80%, a troca já está perto"), 3.0),
        (h(f'2. Peças {G("e serviço")}', "Ajustes > Geral > Sobre mostra se alguma peça foi trocada"), 3.0),
        (h(f'3. Livre da conta {G("do dono anterior")}', "Sem o Buscar iPhone ativado no nome de outra pessoa"), 3.0),
        (h(f'4. Garantia {G("de quem vende")}', "Na Foni BR são 8 meses. A lei exige só 90 dias"), 3.0),
        ('<div class="h">Chame no WhatsApp<span class="tail">link da bio</span></div><div class="slogan">APPLE AO SEU ALCANCE.</div>', 3.4),
    ]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pages = {"feed": await b.new_page(viewport={"width": 1080, "height": 1350}),
                 "story": await b.new_page(viewport={"width": 1080, "height": 1920})}
        for d, nome, fmt, html in P:
            out = os.path.join(ROOT, "posts", d); os.makedirs(out, exist_ok=True)
            await pages[fmt].set_content(html, wait_until="load")
            await pages[fmt].screenshot(path=os.path.join(out, nome), type="jpeg", quality=95)
        await b.close()
    print(len(P), "imagens")
    if "--reel" in sys.argv:
        await reels.render(reel_checklist(), os.path.join(ROOT, "posts", "2026-12-03", "foni_reel_12h_checklist_seminovo.mp4"))

if __name__ == "__main__":
    asyncio.run(main())
