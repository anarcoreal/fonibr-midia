"""Reels de vitrine cinematográficos (09/12 presente de Natal; 13/12 lacrados).
O preço aparece só dentro das artes oficiais (anuncio_produto/gerar.py), que entram inteiras na tela:
a câmera começa perto do produto e recua até o anúncio completo; varredura de luz entre os produtos.
Uso: python3 ferramentas/cinema/reel_vitrine.py
"""
import os, sys, shutil
AQ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQ); sys.path.insert(0, os.path.join(AQ, "..", "semana_0712"))
from cinema import gerar, cena_titulo, cena_fim, cena_anuncio, ROOT  # noqa: E402
import gerar as semana  # noqa: E402

TMP = "/tmp/claude-0/s/913656417412/scratchpad/vitrine_tmp"
REF = "/tmp/claude-0/s/913656417412/scratchpad/ref_vitrine"
FIM = [("Loja de verdade.|*Pode conferir*", "med"),
       ("CNPJ 69.207.688/0001-81|Lacrados com 1 ano de garantia Apple|Seminovos com 8 meses de garantia|Envio para todo o Brasil", "peq"),
       ("Chame no WhatsApp, link da bio", "peq cta")]


def reel(data, nome, tag, titulo, sub, fichas):
    os.makedirs(TMP, exist_ok=True); os.makedirs(REF, exist_ok=True)
    cenas = [dict(tipo="titulo", dur=2.8, html=cena_titulo(tag, [(titulo, ""), (sub, "peq")], top=760))]
    for i, f in enumerate(fichas):
        p = os.path.join(TMP, f"{data}_{f}.jpg"); semana.anuncio(f, p)
        cenas.append(dict(tipo="anuncio", dur=2.3, sweep=True, nopush=True, z0=1.12, dy=70, html=cena_anuncio(p)))
    cenas.append(dict(tipo="fim", dur=4.0, sweep=True, html=cena_fim(FIM, txt_top=760)))
    saida = os.path.join(ROOT, "posts", data, nome)
    dur, refs = gerar(cenas, saida, quadros_ref=(2.2, 3.6, 4.6, dur_fim(cenas) - 1.0), ref_dir=REF)
    shutil.copy(refs[0], saida.replace(".mp4", "_capa.jpg"))
    print(saida, f"{dur:.1f}s")


def dur_fim(cenas):
    return sum(c["dur"] for c in cenas)


if __name__ == "__main__":
    reel("2026-12-09", "foni_reel_0830_presente_natal.mp4", "PRESENTE DE NATAL",
         "Um Apple para|cada *orçamento*", "Apple Watch, iPad e iPhone|de R$\u00a02.700 a R$\u00a04.700 à vista",
         ["watchse3", "iphone14", "iphone15", "watchs12", "ipad11", "iphone14promax", "iphone15promax"])
    reel("2026-12-13", "foni_reel_0830_lacrados.mp4", "LACRADOS",
         "iPhone novo,|*lacrado*", "1 ano de garantia Apple|iPhone 17 e iPhone 18 Pro|a partir de R$\u00a06.380 à vista",
         semana.LACRADOS)
    shutil.rmtree(TMP)
