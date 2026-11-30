"""Pauta 30/11 a 06/12/2026 (aprovada em 30/11): stories de produto no PADRÃO OFICIAL (25/11/2026).
30/11 = último dia da campanha 1 Ano (R$ 300 OFF). De 01/12 em diante, preço cheio e sem linha de promoção.
Uso: python3 semana_3011/anuncios.py
"""
import os, sys, subprocess
AP = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "anuncio_produto")
sys.path.insert(0, AP)
from fichas import FICHAS, PROD  # noqa: E402
POSTS = os.path.join(AP, "..", "..", "posts")

GRADE = [  # (data, arquivo, ficha, último dia da campanha?)
    ("2026-11-30", "foni_story_12h_anuncio_iphone15pro_off.jpg", "iphone15pro", True),
    ("2026-11-30", "foni_story_18h_anuncio_iphone14_off.jpg", "iphone14", True),
    ("2026-12-01", "foni_story_0743_anuncio_iphone14.jpg", "iphone14", False),
    ("2026-12-02", "foni_story_0743_anuncio_iphone15.jpg", "iphone15", False),
    ("2026-12-03", "foni_story_0743_anuncio_iphone14pro.jpg", "iphone14pro", False),
    ("2026-12-04", "foni_story_0743_anuncio_iphone15pro.jpg", "iphone15pro", False),
    ("2026-12-05", "foni_story_0743_anuncio_iphone14promax.jpg", "iphone14promax", False),
    ("2026-12-06", "foni_story_0743_anuncio_iphone15promax.jpg", "iphone15promax", False),
]

for data, nome, ficha, off in GRADE:
    f = dict(FICHAS[ficha])
    if off:
        f["preco"] = float(f["preco"]) - 300
        f["de"] = "À vista, com R$ 300 OFF"
        f["promo"] = "Último dia: até 23h59 de hoje"
    else:
        f.pop("promo", None)
    out = os.path.join(POSTS, data); os.makedirs(out, exist_ok=True)
    args = [sys.executable, os.path.join(AP, "gerar.py"), "--foto", os.path.join(PROD, f.pop("foto")), "--saida", os.path.join(out, nome)]
    for k, v in f.items():
        args += (["--esfumar"] if v else []) if k == "esfumar" else [f"--{k}", str(v)]
    subprocess.run(args, check=True)
    print("ok", data, nome)
