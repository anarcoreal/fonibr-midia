"""Terça 08/12/2026 — primeiro dia do calendário novo (quadro VOCÊ SABIA?).
Feed 08h30: Reel "Em Espera". Stories: 08h30 chamada, 12h Apple Watch SE 3, 15h iPhone 14, 19h30 quiz (app).
Fonte: https://support.apple.com/pt-br/guide/iphone/iph878d77632/ios
Uso: python3 ferramentas/semana_0712/terca_0812.py
"""
import os, sys, asyncio, subprocess, shutil, glob
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import gerar as G0  # noqa: E402  (LINHA_JS, st, anuncio, pecas)
from gerar import page, hero, item, lista, ROOT, LINHA_JS, st, anuncio, ESPACO  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

g = '<span class="g">{}</span>'.format
D = os.path.join(ROOT, "posts", "2026-12-08")
TAG = "VOCÊ SABIA?"
RELOGIO = ('<div style="font-weight:200;font-size:300px;letter-spacing:-8px;line-height:1;color:#fff;margin-bottom:70px">'
           '22:21</div>')

QUADROS = [  # (arquivo, html, segundos)
    ("q1", st(page(RELOGIO + hero(f'Seu iPhone {g("vira um relógio de mesa")}', "É o recurso Em Espera"), "story",
                   badge=TAG, kind="cover"), "meio"), 3.0),
    ("q2", st(page(item("1", f'No carregador, {g("deitado de lado")}',
                        "Conecte o iPhone ao carregador, apoie de lado e aperte o botão lateral",
                        "Funciona no iOS 17 ou posterior"), "story", kind="inner"), "meio"), 3.4),
    ("q3", st(page(item("2", f'Relógio, fotos {g("ou widgets")}',
                        "Deslize para os lados para trocar de tela. Para cima e para baixo, muda o estilo",
                        "Também mostra Atividades ao Vivo em tela cheia"), "story", kind="inner"), "meio"), 3.4),
    ("q4", st(page(item("3", f'À noite, {g("fica vermelho")}',
                        "Com o Modo Noite, a tela se adapta à pouca luz e mostra tudo em vermelho",
                        "Para não atrapalhar o sono"), "story", kind="inner"), "meio"), 3.4),
    ("q5", st(page(item("4", f'Para ativar, {g("Ajustes > Em Espera")}',
                        "Em Tela, escolha se ela apaga sozinha ou fica sempre acesa",
                        "Tela sempre ativa nos modelos compatíveis"), "story", kind="inner"), "meio"), 3.4),
    ("q6", st(page(lista(f'Salve para testar {g("hoje à noite")}',
                         ["Lacrados: 1 ano de garantia Apple", "Seminovos: 8 meses de garantia", "Envio para todo o Brasil"],
                         "Chame no WhatsApp, link da bio"), "story", kind="inner"), "meio"), 3.4),
]
STORIES = [
    ("foni_story_0830_vocesabia.jpg", st(page(hero(f'Você sabia? {g("Seu iPhone vira relógio de mesa")}',
                                                   "Novo quadro da Foni BR: um recurso escondido por semana",
                                                   "TOQUE NO PERFIL PARA VER O REEL &rarr;"), "story"), "meio")),
    ("foni_story_1930_quiz_emespera.jpg", st(page(hero(f'Você já usou o {g("Em Espera?")}', "Responda o quiz abaixo") + ESPACO,
                                                  "story"), "alto")),
]


async def main():
    for f in glob.glob(os.path.join(D, "*")):  # pauta antiga do dia sai
        os.remove(f)
    tmp = os.path.join(AQUI, "_tmp08"); os.makedirs(tmp, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for nome, html in [(os.path.join(tmp, q + ".jpg"), h) for q, h, _ in QUADROS] + \
                          [(os.path.join(D, n), h) for n, h in STORIES]:
            await pg.set_content(html, wait_until="load")
            r = await pg.evaluate(LINHA_JS, 1920)
            if r != "ok":
                print(os.path.basename(nome), "linha", r)
            await pg.screenshot(path=nome, type="jpeg", quality=95)
        await b.close()
    anuncio("watchse3", os.path.join(D, "foni_story_12h_anuncio_watchse3.jpg"))
    anuncio("iphone14", os.path.join(D, "foni_story_15h_anuncio_iphone14.jpg"))
    # Reel
    X, cmd, t = 0.35, ["ffmpeg", "-y", "-loglevel", "error"], 0
    for q, _, d in QUADROS:
        cmd += ["-loop", "1", "-framerate", "30", "-t", f"{d}", "-i", os.path.join(tmp, q + ".jpg")]
    cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    fc, prev, t = [], "0:v", QUADROS[0][2]
    for i in range(1, len(QUADROS)):
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={X}:offset={t - X:.2f}[v{i}]")
        prev, t = f"v{i}", t + QUADROS[i][2] - X
    out = os.path.join(D, "foni_reel_0830_vocesabia_em_espera.mp4")
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{prev}]", "-map", f"{len(QUADROS)}:a", "-t", f"{t:.2f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac",
            "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    shutil.copy(os.path.join(tmp, "q1.jpg"), out.replace(".mp4", "_capa.jpg"))
    shutil.copytree(tmp, os.path.join(os.path.dirname(ROOT), "_quadros_0812"), dirs_exist_ok=True)
    shutil.rmtree(tmp)
    print(out, f"{t:.1f}s")


if __name__ == "__main__":
    asyncio.run(main())
