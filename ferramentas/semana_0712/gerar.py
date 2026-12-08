"""Semana 08 a 13/12/2026 — refeita com mix de produtos (aprovada pelo Leonardo em 07/12 sem nova revisão).
Feed dia sim, dia não às 08h30: 09 (Reel presente de Natal), 11 (carrossel golpe), 13 (Reel lacrados).
Stories 08h30, 12h e 19h30 todos os dias. Anúncios com preço: SÓ o padrão oficial (anuncio_produto/gerar.py).
Garantia (Leonardo, 07/12): lacrados 1 ano de garantia Apple; seminovos 8 meses pela Foni BR.
Uso: python3 ferramentas/semana_0712/gerar.py
"""
import os, sys, asyncio, subprocess, shutil
AQUI = os.path.dirname(os.path.abspath(__file__))
AP = os.path.join(AQUI, "..", "anuncio_produto")
sys.path.insert(0, os.path.join(AQUI, "..", "campanha_1ano")); sys.path.insert(0, AP)
from playwright.async_api import async_playwright  # noqa: E402
from pecas import page, hero, one, lista, item, ROOT  # noqa: E402
from fichas import FICHAS, PROD  # noqa: E402

G = '<span class="g">{}</span>'.format
WA = "CHAME NO WHATSAPP, LINK DA BIO &rarr;"
ESPACO = '<div style="height:330px"></div>'  # área livre para figurinha
MEIO = 'class="blk" style="top:50%;transform:translateY(-50%)"'
POS = {"alto": 'class="blk" style="top:470px"', "baixo": 'class="blk" style="bottom:470px"', "meio": MEIO}
BIG = ("<style>.rows div{font-size:44px;padding:28px 0}.bd{font-size:40px}.cta{font-size:40px}"
       ".note{font-size:34px}</style>")
GAR_APPLE = "1 ano de garantia Apple"
P = []  # (data, arquivo, fmt, html)

LINHA_JS = """(H) => {
  const k = H / 1350;
  const cands = [`M-60 ${H-200} Q540 ${H-340} 1140 ${H-260}`, `M-60 ${Math.round(330*k)} Q500 ${Math.round(150*k)} 1140 ${Math.round(120*k)}`,
                 `M-60 ${Math.round(760*k)} Q560 ${Math.round(610*k)} 1140 ${Math.round(700*k)}`, `M1000 160 Q900 ${H/2} 1010 ${H+50}`];
  const svg = document.querySelector('svg.glow'); if (!svg) return 'sem linha';
  const paths = [...svg.querySelectorAll('path')];
  const rects = [];
  const walk = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walk.nextNode()) { const n = walk.currentNode; if (!n.textContent.trim()) continue;
    const r = document.createRange(); r.selectNodeContents(n); rects.push(...r.getClientRects()); }
  document.querySelectorAll('.logo img').forEach(i => rects.push(i.getBoundingClientRect()));
  const PAD = 60;
  const bate = d => { paths[1].setAttribute('d', d); const L = paths[1].getTotalLength();
    for (let t = 0; t <= L; t += 8) { const p = paths[1].getPointAtLength(t);
      if (p.x < 0 || p.x > 1080) continue;
      for (const r of rects) if (p.x > r.left - PAD && p.x < r.right + PAD && p.y > r.top - PAD && p.y < r.bottom + PAD) return true; }
    return false; };
  const atual = paths[1].getAttribute('d');
  for (const d of [atual, ...cands]) { if (!bate(d)) { paths.forEach(x => x.setAttribute('d', d)); return d === atual ? 'ok' : 'movida'; } }
  svg.remove(); return 'removida';
}"""


# fichas extras (preços de estoque/precos.md, 03/12/2026)
NOVOS = {
    "watchse3": dict(modelo="Apple Watch SE 3", cond="Novo", specs="40 mm ou 44 mm:Tamanho", de="À vista, a partir de",
                     preco=2700, cores="Meia-noite:#1f2329 ou Estelar:#e9dfcf", garantia=GAR_APPLE, tamanho="pro",
                     esfumar=True, cortado=True, limiar=40, foto="apple-watch-se3/watchse3_estelar.png"),
    "watchs12": dict(modelo="Apple Watch Series 12", cond="Novo", specs="42 mm ou 46 mm:Tamanho", de="À vista, a partir de",
                     preco=3680, cores="Preto:#1c1c1e, Cinza-espacial:#6b6b70, Bronze:#a8785a ou Dourado-claro:#e3cfae",
                     garantia=GAR_APPLE, tamanho="pro", esfumar=True, cortado=True, foto="apple-watch-s12/watchs12_bronze.png"),
    "ipad11": dict(modelo="iPad", cond="11ª geração", specs="A16:Chip|128 GB:Armazenamento|Wi-Fi:Conexão",
                   de="À vista, a partir de", preco=4025, cores="Prata, Azul:#7ea7d8 ou Rosa:#ee6f8f", garantia=GAR_APPLE,
                   tamanho="pro", limiar=52, foto="ipad-11/ipad11_azul_frente.png"),
}
LACRADOS = ["iphone17", "iphone17pro", "iphone17promax", "iphone18pro", "iphone18promax"]


def ficha(nome):
    f = dict(NOVOS.get(nome) or FICHAS[nome]); f.pop("promo", None)  # sem linha de campanha (encerrada em 30/11)
    if nome in LACRADOS:
        f["garantia"] = GAR_APPLE
    return f


def st(html, pos="meio"):
    return html.replace(MEIO, POS[pos]).replace("</head>", BIG + "</head>")


def add(d, nome, fmt, html):
    P.append((d, nome, fmt, html))


LOJA = ["FONI BR LTDA, CNPJ 69.207.688/0001-81", "Estamos no Reclame Aqui", "Lacrados: 1 ano de garantia Apple",
        "Seminovos: 8 meses de garantia", "Envio para todo o Brasil"]

# ================================================================ 08/12 (ter)
add("2026-12-08", "foni_story_1930_enquete_pro.jpg", "story",
    st(page(hero(f'iPhone Pro {G("ou o normal?")}', "Vote abaixo. Quem votar recebe o preço no direct") + ESPACO, "story"), "alto"))

# ================================================================ 09/12 (qua) — FEED: Reel presente de Natal
add("2026-12-09", "foni_story_0830_reel_natal.jpg", "story",
    st(page(hero(f'Presente de Natal {G("por orçamento")}', "Apple Watch, iPad e iPhone de R$ 2.700 a R$ 4.700",
                 "TOQUE NO PERFIL PARA VER O REEL &rarr;"), "story"), "meio"))
add("2026-12-09", "foni_story_1930_garantia.jpg", "story",
    st(page(lista(f'Garantia de verdade. {G("A lei exige 90 dias")}',
                  ["Lacrados: 1 ano de garantia Apple", "Seminovos: 8 meses pela Foni BR", "Termo de garantia digital"],
                  "Chame no WhatsApp, link da bio"), "story", kind="inner"), "alto"))
add("2026-12-09", "_reel_capa.jpg", "story",
    st(page(hero(f'Presente de Natal {G("por orçamento")}', "Apple Watch, iPad e iPhone de R$ 2.700 a R$ 4.700"), "story"), "meio"))
add("2026-12-09", "_reel_fecho.jpg", "story",
    st(page(lista(f'Loja de verdade. {G("Pode conferir")}', LOJA, "Chame no WhatsApp, link da bio"), "story", kind="inner"), "meio"))

# ================================================================ 10/12 (qui)
add("2026-12-10", "foni_story_1930_caixinha_duvida.jpg", "story",
    st(page(hero(f'Dúvida sobre iPhone, {G("Apple Watch ou iPad?")}', "Mande abaixo. A gente responde nos stories") + ESPACO, "story"), "alto"))

# ================================================================ 11/12 (sex) — FEED: carrossel golpe
d, base = "2026-12-11", "foni_0830_golpe"
itens = [("1", "CNPJ ativo", "Loja séria tem empresa aberta. Dá para consultar o CNPJ no site da Receita Federal",
          "Foni BR: FONI BR LTDA, CNPJ 69.207.688/0001-81"),
         ("2", "Reclame Aqui", "Procure a empresa e veja como ela responde aos clientes", "A Foni BR está no Reclame Aqui. Pode conferir"),
         ("3", "Garantia formalizada", "Garantia combinada só na conversa não protege você",
          "Na Foni BR: 1 ano de garantia Apple nos lacrados e 8 meses nos seminovos, com termo de garantia digital"),
         ("4", "Dados do aparelho", "Peça armazenamento, cor e saúde da bateria antes de fechar",
          "Nos anúncios da Foni BR a saúde da bateria já vem informada"),
         ("5", "Preço bom demais", "iPhone muito abaixo do mercado costuma ser golpe",
          "Desconfie de pressa e de pagamento em conta de pessoa física")]
n = len(itens) + 2
add(d, f"{base}_01.jpg", "feed", page(one(f'iPhone pela internet {G("sem cair em golpe")}', "5 coisas para conferir antes de pagar"),
                                       "feed", pg=f"01/{n:02d}", swipe=True))
for i, (num, t, b, nt) in enumerate(itens, 2):
    add(d, f"{base}_{i:02d}.jpg", "feed", page(item(num, t, b, nt), "feed", pg=f"{i:02d}/{n:02d}"))
add(d, f"{base}_{n:02d}.jpg", "feed", page(lista(f'Loja de verdade. {G("Pode conferir")}', LOJA, "Chame no WhatsApp, link da bio"),
                                            "feed", pg=f"{n:02d}/{n:02d}"))
add(d, "foni_story_0830_golpe.jpg", "story",
    st(page(hero(f'Vai comprar iPhone online? {G("Confira 5 coisas")}', "CNPJ, Reclame Aqui, garantia, dados do aparelho e preço",
                 "TOQUE NO PERFIL PARA VER O POST &rarr;"), "story"), "meio"))
add(d, "foni_story_1930_foni_upgrade.jpg", "story",
    st(page(hero(f'Comprou aqui? {G("Seu iPhone vira crédito")}',
                 "Com o Foni Upgrade, a gente recompra o aparelho comprado na Foni BR em até 12 meses, em bom estado, como crédito na troca por outro",
                 WA), "story"), "alto"))

# ================================================================ 12/12 (sáb)
add("2026-12-12", "foni_story_1930_enquete_natal.jpg", "story",
    st(page(hero(f'Neste Natal, {G("dar ou ganhar um Apple?")}', "Vote abaixo") + ESPACO, "story"), "alto"))

# ================================================================ 13/12 (dom) — FEED: Reel lacrados
add("2026-12-13", "foni_story_0830_reel_lacrados.jpg", "story",
    st(page(hero(f'iPhone lacrado {G("com 1 ano de garantia Apple")}', "iPhone 17 e iPhone 18 Pro, a partir de R$ 6.380",
                 "TOQUE NO PERFIL PARA VER O REEL &rarr;"), "story"), "meio"))
add("2026-12-13", "_reel_capa.jpg", "story",
    st(page(hero(f'iPhone lacrado {G("com 1 ano de garantia Apple")}', "iPhone 17 e iPhone 18 Pro, a partir de R$ 6.380"), "story"), "meio"))
add("2026-12-13", "_reel_fecho.jpg", "story",
    st(page(lista(f'Loja de verdade. {G("Pode conferir")}', LOJA, "Chame no WhatsApp, link da bio"), "story", kind="inner"), "meio"))
add("2026-12-13", "foni_story_1930_caixinha_natal.jpg", "story",
    st(page(hero(f'O que você quer {G("ganhar de Natal?")}', "Responda abaixo. A gente manda o preço") + ESPACO, "story"), "alto"))

# ================================================================ anúncios oficiais (padrão 25/11)
ANUNCIOS = [
    ("2026-12-08", "foni_story_0830_anuncio_watchse3.jpg", "watchse3"),
    ("2026-12-08", "foni_story_12h_anuncio_iphone14.jpg", "iphone14"),
    ("2026-12-09", "foni_story_12h_anuncio_ipad11.jpg", "ipad11"),
    ("2026-12-10", "foni_story_0830_anuncio_watchs12.jpg", "watchs12"),
    ("2026-12-10", "foni_story_12h_anuncio_iphone15promax.jpg", "iphone15promax"),
    ("2026-12-11", "foni_story_12h_anuncio_iphone17.jpg", "iphone17"),
    ("2026-12-12", "foni_story_0830_anuncio_iphone15.jpg", "iphone15"),
    ("2026-12-12", "foni_story_12h_anuncio_iphone14promax.jpg", "iphone14promax"),
    ("2026-12-13", "foni_story_12h_anuncio_iphone15pro.jpg", "iphone15pro"),
]
REELS = {  # data: (arquivo, fichas na ordem)
    "2026-12-09": ("foni_reel_0830_presente_natal.mp4",
                   ["watchse3", "iphone14", "iphone15", "watchs12", "ipad11", "iphone14promax", "iphone15promax"]),
    "2026-12-13": ("foni_reel_0830_lacrados.mp4", LACRADOS),
}


def anuncio(nome, saida):
    f = ficha(nome)
    args = [sys.executable, os.path.join(AP, "gerar.py"), "--foto", os.path.join(PROD, f.pop("foto")), "--saida", saida]
    for k, v in f.items():
        args += ([f"--{k}"] if v else []) if k in ("esfumar", "cortado") else [f"--{k}", str(v)]
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL)


def reel(data, nomes, out, tmp):
    pasta = os.path.join(ROOT, "posts", data)
    quadros = [(os.path.join(pasta, "_reel_capa.jpg"), 2.6)]
    for nm in nomes:
        p = os.path.join(tmp, f"{data}_{nm}.jpg"); anuncio(nm, p); quadros.append((p, 2.4))
    quadros.append((os.path.join(pasta, "_reel_fecho.jpg"), 3.4))
    X = 0.35
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for p, dd in quadros:
        cmd += ["-loop", "1", "-framerate", "30", "-t", f"{dd}", "-i", p]
    cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    fc, prev, t = [], "0:v", quadros[0][1]
    for i in range(1, len(quadros)):
        fc.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={X}:offset={t - X:.2f}[v{i}]")
        prev, t = f"v{i}", t + quadros[i][1] - X
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{prev}]", "-map", f"{len(quadros)}:a", "-t", f"{t:.2f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-movflags", "+faststart",
            os.path.join(pasta, out)]
    subprocess.run(cmd, check=True)
    shutil.copy(quadros[0][0], os.path.join(pasta, out.replace(".mp4", "_capa.jpg")))
    for f in ("_reel_capa.jpg", "_reel_fecho.jpg"):
        os.remove(os.path.join(pasta, f))
    print(out, f"{t:.1f}s")


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pages = {"feed": await b.new_page(viewport={"width": 1080, "height": 1350}),
                 "story": await b.new_page(viewport={"width": 1080, "height": 1920})}
        for d, nome, fmt, html in P:
            out = os.path.join(ROOT, "posts", d); os.makedirs(out, exist_ok=True)
            await pages[fmt].set_content(html, wait_until="load")
            r = await pages[fmt].evaluate(LINHA_JS, 1350 if fmt == "feed" else 1920)
            if r != "ok":
                print(d, nome, "linha", r)
            await pages[fmt].screenshot(path=os.path.join(out, nome), type="jpeg", quality=95)
        await b.close()
    for d, nome, fz in ANUNCIOS:
        anuncio(fz, os.path.join(ROOT, "posts", d, nome))
    tmp = os.path.join(AQUI, "_tmp"); os.makedirs(tmp, exist_ok=True)
    for d, (out, nomes) in REELS.items():
        reel(d, nomes, out, tmp)
    shutil.rmtree(tmp)


if __name__ == "__main__":
    asyncio.run(main())
