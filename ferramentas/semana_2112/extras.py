"""Stories extras da semana 21 a 27/12/2026: 17h30 confiança (sem preço) e anúncios oficiais às 12h, 15h, 18h30 e 21h.
Regra do Leonardo em 13/12/2026: no mínimo 4 produtos diferentes por dia; produto repetido na semana sai em OUTRA cor oficial,
que esteja em estoque/precos.md, listada na ficha e com foto em produtos/. Nomes de cor oficiais da Apple no Brasil (CORES em gerar.py).
Uso: python3 ferramentas/semana_2112/extras.py
"""
import os, sys, asyncio, importlib.util
AQ = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("semana2112", os.path.join(AQ, "gerar.py"))
sm = importlib.util.module_from_spec(spec); spec.loader.exec_module(sm)
from playwright.async_api import async_playwright  # noqa: E402
from gerar import LOJA  # noqa: E402  (semana_0712, já no sys.path)

g = sm.g
CTA = "Chame no WhatsApp, link da bio"
CONF = [
    ("2026-12-21", sm.hero(f'Lacrados com {g("1 ano de garantia Apple")}', "Envio para todo o Brasil", CTA)),
    ("2026-12-22", sm.hero(f'8 meses de garantia {g("nos seminovos")}', "A lei exige só 90 dias. Garantia com termo digital", CTA)),
    ("2026-12-23", sm.hero(f'Estamos no {g("Reclame Aqui")}', "Pode conferir: FONI BR LTDA", CTA)),
    ("2026-12-24", sm.hero(f'Foni {g("Upgrade")}', "Comprou na Foni BR? Em até 12 meses, seu aparelho vira crédito na troca por outro", CTA)),
    ("2026-12-25", sm.hero(f'Garantia com {g("termo digital")}', "Tudo registrado, sem papel para perder", CTA)),
    ("2026-12-26", sm.lista(f'Loja de verdade. {g("Pode conferir")}', LOJA, CTA)),
    ("2026-12-27", sm.hero(f'Envio para {g("todo o Brasil")}', "Atendimento pelo WhatsApp do pedido à entrega", CTA)),
]
# (dia, hora, ficha, foto da cor, parâmetros extras)
ANUNCIOS = [
    ("2026-12-21", "12h", "iphone18promax", "iphone-18-pro/iphone18pro_glacier.png"),
    ("2026-12-21", "15h", "iphone14", "iphone-14/iphone14_preto.png"),
    ("2026-12-21", "1830", "watchs12", "apple-watch-s12/watchs12_bronze.png"),
    ("2026-12-21", "21h", "iphone16", "iphone-16/iphone16_branco.png"),
    ("2026-12-22", "12h", "iphone17", "iphone-17/iphone17_azul.png"),
    ("2026-12-22", "15h", "iphone15pro", "iphone-15-pro/iphone15pro_natural.png"),
    ("2026-12-22", "1830", "iphone14pro", "iphone-14-pro/iphone14pro_dourado.png"),
    ("2026-12-22", "21h", "iphone18pro", "iphone-18-pro/iphone18pro_burgundy.png"),
    ("2026-12-23", "12h", "watchse3", "apple-watch-se3/watchse3_estelar.png"),
    ("2026-12-23", "15h", "watchs12", "apple-watch-s12/watchs12_cinza.png"),
    ("2026-12-23", "1830", "iphone17promax", "iphone-17-pro/iphone17pro_laranja.png"),
    ("2026-12-23", "21h", "iphone14promax", "iphone-14-pro/iphone14pro_roxo.png"),
    ("2026-12-24", "12h", "ipad11", "ipad-11/ipad11_azul_frente.png"),
    ("2026-12-24", "15h", "iphone16", "iphone-16/iphone16_rosa.png"),
    ("2026-12-24", "1830", "iphone15", "iphone-15/iphone15_preto.png"),
    ("2026-12-24", "21h", "iphone18pro", "iphone-18-pro/iphone18pro_glacier.png"),
    ("2026-12-25", "12h", "iphone17promax", "iphone-17-pro/iphone17pro_azul.png"),
    ("2026-12-25", "15h", "watchse3", "apple-watch-se3/watchse3_meianoite.png"),
    ("2026-12-25", "1830", "iphone14", "iphone-14/iphone14_lilas.png"),
    ("2026-12-25", "21h", "iphone17", "iphone-17/iphone17_lavanda.png", {"limiar": 40}),
    ("2026-12-26", "12h", "iphone18promax", "iphone-18-pro/iphone18pro_preto.png", {"limiar": 40}),
    ("2026-12-26", "15h", "iphone14pro", "iphone-14-pro/iphone14pro_prata.png"),
    ("2026-12-26", "1830", "iphone11", "iphone-11/iphone11_branco.png"),
    ("2026-12-26", "21h", "iphone17", "iphone-17/iphone17_verde.png", {"limiar": 40}),
    ("2026-12-27", "12h", "iphone17pro", "iphone-17-pro/iphone17pro_laranja.png"),  # 17 Pro Max prata descartado: foto deixa caixa de fundo aparecer
    ("2026-12-27", "15h", "iphone15promax", "iphone-15-pro/iphone15pro_natural.png"),
    ("2026-12-27", "1830", "iphone14", "iphone-14/iphone14_azul.png"),
    ("2026-12-27", "21h", "iphone18pro", "iphone-18-pro/iphone18pro_prata.png"),
]


def nome_cor(foto):
    return os.path.splitext(os.path.basename(foto))[0].split("_", 1)[1].replace("_frente", "")


async def confianca():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for d, inner in CONF:
            await pg.set_content(sm.st(sm.page(inner, "story", kind="inner" if d == "2026-12-26" else None)).replace("</head>", "<style>h1,.bd,.cta{text-wrap:balance}</style></head>", 1), wait_until="load")
            print(d, "confiança", await pg.evaluate(sm.LINHA_JS, 1920))
            await pg.screenshot(path=os.path.join(sm.ROOT, "posts", d, "foni_story_1730_confianca.jpg"), type="jpeg", quality=95)
        await b.close()


if __name__ == "__main__":
    # checagem da regra de cor: mesmo produto nunca com a mesma cor na semana; 4 produtos diferentes por dia
    vistos = set()
    for d, h, fz, foto, *ex in ANUNCIOS:
        assert (fz, nome_cor(foto)) not in vistos, (fz, foto); vistos.add((fz, nome_cor(foto)))
    for d in sorted({a[0] for a in ANUNCIOS}):
        assert len({a[2] for a in ANUNCIOS if a[0] == d}) >= 4, d
    asyncio.run(confianca())
    for d, h, fz, foto, *ex in ANUNCIOS:
        sm.anuncio(fz, os.path.join(sm.ROOT, "posts", d, f"foni_story_{h}_anuncio_{fz}_{nome_cor(foto)}.jpg"), foto, ex[0] if ex else None)
    print("ok")
