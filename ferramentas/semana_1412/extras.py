"""Stories extras da semana 14 a 20/12 (pedido do Leonardo em 13/12/2026: mais volume no story).
17h30 confiança (sem preço) · 21h terceiro anúncio oficial · qua/dom 10h slides 02-04 do carrossel em 9:16.
O vídeo do Reel no story às 10h usa o próprio .mp4 do dia (sem arquivo novo).
Uso: python3 ferramentas/semana_1412/extras.py
"""
import os, sys, asyncio, subprocess
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQ, "..", "semana_0712")); sys.path.append(os.path.join(AQ, "..", "anuncio_produto"))
from gerar import page, hero, lista, ROOT, LINHA_JS, st, anuncio, LOJA  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

g = '<span class="g">{}</span>'.format
CTA = "Chame no WhatsApp, link da bio"
CONF = [
    ("2026-12-14", hero(f'8 meses de garantia {g("nos seminovos")}', "A lei exige só 90 dias. Garantia com termo digital", CTA)),
    ("2026-12-15", hero(f'Foni {g("Upgrade")}', "Comprou na Foni BR? Em até 12 meses, seu aparelho vira crédito na troca por outro", CTA)),
    ("2026-12-16", hero(f'Lacrados com {g("1 ano de garantia Apple")}', "Envio para todo o Brasil", CTA)),
    ("2026-12-17", hero(f'Estamos no {g("Reclame Aqui")}', "Pode conferir: FONI BR LTDA", CTA)),
    ("2026-12-18", hero(f'Envio para {g("todo o Brasil")}', "Atendimento pelo WhatsApp do pedido à entrega", CTA)),
    ("2026-12-19", lista(f'Loja de verdade. {g("Pode conferir")}', LOJA, CTA)),
    ("2026-12-20", hero(f'Garantia com {g("termo digital")}', "Tudo registrado, sem papel para perder", CTA)),
]
# Anúncios do story: no mínimo 4 produtos diferentes por dia (12h, 15h, 18h30 e 21h). Regra do Leonardo em 13/12/2026:
# produto repetido na semana sai em OUTRA cor oficial, que esteja em estoque/precos.md e tenha foto em produtos/.
# (dia, hora, ficha, foto da cor)
ANUNCIOS = [
    ("2026-12-14", "12h", "ipad11", "ipad-11/ipad11_azul_frente.png"),
    ("2026-12-14", "15h", "iphone14pro", "iphone-14-pro/iphone14pro_dourado.png"),
    ("2026-12-14", "1830", "watchse3", "apple-watch-se3/watchse3_estelar.png"),
    ("2026-12-14", "21h", "iphone18pro", "iphone-18-pro/iphone18pro_burgundy.png"),
    ("2026-12-15", "12h", "watchs12", "apple-watch-s12/watchs12_bronze.png"),
    ("2026-12-15", "15h", "iphone15", "iphone-15/iphone15_preto.png"),
    ("2026-12-15", "1830", "iphone16", "iphone-16/iphone16_preto.png"),
    ("2026-12-15", "21h", "iphone17promax", "iphone-17-pro/iphone17pro_laranja.png"),
    ("2026-12-16", "12h", "iphone17", "iphone-17/iphone17_verde.png", {"limiar": 40}),
    ("2026-12-16", "15h", "iphone16", "iphone-16/iphone16_branco.png"),
    ("2026-12-16", "1830", "iphone14", "iphone-14/iphone14_preto.png"),
    ("2026-12-16", "21h", "iphone15pro", "iphone-15-pro/iphone15pro_natural.png"),
    ("2026-12-17", "12h", "watchse3", "apple-watch-se3/watchse3_meianoite.png"),
    ("2026-12-17", "15h", "iphone15promax", "iphone-15-pro/iphone15pro_natural.png"),
    ("2026-12-17", "1830", "iphone17", "iphone-17/iphone17_lavanda.png", {"limiar": 40}),
    ("2026-12-17", "21h", "iphone14promax", "iphone-14-pro/iphone14pro_roxo.png"),
    ("2026-12-18", "12h", "iphone17", "iphone-17/iphone17_azul.png"),
    ("2026-12-18", "15h", "watchs12", "apple-watch-s12/watchs12_cinza.png"),
    ("2026-12-18", "1830", "iphone14", "iphone-14/iphone14_lilas.png"),
    ("2026-12-18", "21h", "iphone18pro", "iphone-18-pro/iphone18pro_glacier.png"),
    ("2026-12-19", "12h", "iphone17promax", "iphone-17-pro/iphone17pro_azul.png"),
    ("2026-12-19", "15h", "iphone14pro", "iphone-14-pro/iphone14pro_prata.png"),
    ("2026-12-19", "1830", "iphone16", "iphone-16/iphone16_rosa.png"),
    ("2026-12-19", "21h", "iphone15", "iphone-15/iphone15_azul.png"),
    ("2026-12-20", "12h", "iphone18pro", "iphone-18-pro/iphone18pro_preto.png", {"limiar": 40}),
    ("2026-12-20", "15h", "iphone17", "iphone-17/iphone17_branco.png"),
    ("2026-12-20", "1830", "iphone14", "iphone-14/iphone14_azul.png"),
    ("2026-12-20", "21h", "iphone17promax", "iphone-17-pro/iphone17pro_prata.png"),
]


def anuncio_cor(nome, foto, saida, extra=None):
    """Anúncio oficial (gerar.py) com a foto de outra cor oficial; preço e cores continuam os da ficha."""
    import gerar as g0
    f = g0.ficha(nome); f.pop("foto"); f.update(extra or {})
    args = [sys.executable, os.path.join(g0.AP, "gerar.py"), "--foto", os.path.join(g0.PROD, foto), "--saida", saida]
    for k, v in f.items():
        args += ([f"--{k}"] if v else []) if k in ("esfumar", "cortado") else [f"--{k}", str(v)]
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL)
CARROSSEIS = [("2026-12-16", "foni_0830_iphone16_x_17"), ("2026-12-20", "foni_0830_historia_airpods")]


async def confianca():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for d, inner in CONF:
            await pg.set_content(st(page(inner, "story", kind="inner" if d == "2026-12-19" else None)), wait_until="load")
            r = await pg.evaluate(LINHA_JS, 1920)
            print(d, "confiança", r)
            await pg.screenshot(path=os.path.join(ROOT, "posts", d, "foni_story_1730_confianca.jpg"), type="jpeg", quality=95)
        await b.close()


if __name__ == "__main__":
    asyncio.run(confianca())
    import glob
    for f in glob.glob(os.path.join(ROOT, "posts", "2026-12-*", "foni_story_*_anuncio_*.jpg")):
        if "2026-12-1" in f and f.split("/posts/")[1][:10] >= "2026-12-14" or "2026-12-20" in f:
            os.remove(f)
    for d, h, fz, foto, *ex in ANUNCIOS:
        cor = os.path.splitext(os.path.basename(foto))[0].split("_", 1)[1].replace("_frente", "")
        anuncio_cor(fz, foto, os.path.join(ROOT, "posts", d, f"foni_story_{h}_anuncio_{fz}_{cor}.jpg"), ex[0] if ex else None)
    for d, base in CARROSSEIS:
        for i in (2, 3, 4):
            src = os.path.join(ROOT, "posts", d, f"{base}_{i:02d}.jpg")
            out = os.path.join(ROOT, "posts", d, f"foni_story_10h_carrossel_{i:02d}.jpg")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-vf", "pad=1080:1920:0:285:black", "-q:v", "2", out], check=True)
    print("ok")
