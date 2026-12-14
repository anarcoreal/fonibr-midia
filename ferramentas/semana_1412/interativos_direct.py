"""Stories das 19h30 de 14 a 20/12 sem figurinha (13/12/2026: Leonardo quer tudo automático, e a API
do Instagram não publica enquete, quiz nem caixinha). Mesmo texto da pauta, resposta pelo direct.
Uso: python3 ferramentas/semana_1412/interativos_direct.py
"""
import os, sys, asyncio
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQ, "..", "semana_0712"))
from gerar import page, hero, ROOT, LINHA_JS, st  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

g = '<span class="g">{}</span>'.format
DM = "RESPONDA NO DIRECT &rarr;"
P = [
    ("2026-12-14", "foni_story_1930_enquete_ipad.jpg",
     hero(f'Para que você usaria {g("um iPad?")}', "Estudar, trabalhar ou assistir", DM)),
    ("2026-12-15", "foni_story_1930_quiz_tocar_atras.jpg",
     hero(f'Onde se ativa o {g("Tocar Atrás?")}', "Acha que sabe? Manda a resposta", DM)),
    ("2026-12-16", "foni_story_1930_enquete_16_17.jpg",
     hero(f'Qual você {g("escolheria?")}', "iPhone 16 ou iPhone 17", DM)),
    ("2026-12-17", "foni_story_1930_enquete_watch_mac.jpg",
     hero(f'Você já usa o Apple Watch {g("para abrir o Mac?")}', "Sim ou ainda não", DM)),
    ("2026-12-18", "foni_story_1930_caixinha_natal.jpg",
     hero(f'Ainda sem presente {g("de Natal?")}', "Mande o seu orçamento. A gente indica o\u00a0Apple certo", DM)),
    ("2026-12-19", "foni_story_1930_enquete_fotos.jpg",
     hero(f'Você usa o Modo Noite {g("do iPhone?")}', "Sempre ou nunca usou", DM)),
    ("2026-12-20", "foni_story_1930_quiz_airpods.jpg",
     hero(f'Em que ano chegaram {g("os primeiros AirPods?")}', "2014, 2016 ou 2019", DM)),
]


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for d, nome, inner in P:
            await pg.set_content(st(page(inner, "story"), "meio"), wait_until="load")
            r = await pg.evaluate(LINHA_JS, 1920)
            if r != "ok":
                print(nome, "linha", r)
            await pg.screenshot(path=os.path.join(ROOT, "posts", d, nome), type="jpeg", quality=95)
        await b.close()


if __name__ == "__main__":
    asyncio.run(main())
