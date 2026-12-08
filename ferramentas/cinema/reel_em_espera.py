"""Reel 08/12/2026 — VOCÊ SABIA? Em Espera (versão cinematográfica).
Fonte: https://support.apple.com/pt-br/guide/iphone/iph878d77632/ios
Uso: python3 ferramentas/cinema/reel_em_espera.py
"""
import os, sys, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cinema import gerar, cena_titulo, cena_fim, palavras, ROOT  # noqa: E402

REF = "/tmp/claude-0/s/913656417412/scratchpad/ref_emespera"
os.makedirs(REF, exist_ok=True)


def fone(tela):
    return f'<div class="fone"><div class="cabo"></div><div class="tela">{tela}</div></div>'


RELOGIO = '<div class="rel">22:21</div>'
WIDGETS = ('<div class="wid"><div class="card"><b>TERÇA</b><i>8</i><s>Dezembro</s></div>'
           '<div class="card" style="display:flex;align-items:center;justify-content:center"><i style="font-size:118px">22:21</i></div></div>')


def legenda(txt, top=1440):
    return f'<div class="txt bloco" style="top:{top}px">{palavras(txt)}</div>'


EXTRA = r"""
CENA_FN.fone=(el,lt,d,c)=>{
  const f=el.querySelector('.fone'), cabo=el.querySelector('.cabo'), rel=el.querySelector('.rel');
  const r=EI(P(lt,0.1,1.1)); f.style.transform=`rotate(${-90*(1-r)}deg) scale(${0.62+0.38*r})`; f.style.opacity=E(P(lt,0,.5));
  const k=E(P(lt,0.9,1.5)); cabo.style.transform=`translateX(${(1-k)*420}px)`; cabo.style.opacity=k;
  const on=E(P(lt,1.5,2.1)); rel.style.opacity=on; rel.style.transform=`scale(${1.1-.1*on})`; rel.style.filter=`blur(${(1-on)*12}px)`;
  palavras(el.querySelector('.bloco'),lt,0.5);
};
CENA_FN.widgets=(el,lt,d,c)=>{
  const rel=el.querySelector('.rel'), wid=el.querySelector('.wid'); const s=EI(P(lt,0.9,1.5));
  rel.style.transform=`translateX(${-s*110}%)`; wid.style.transform=`translateX(${(1-s)*110}%)`;
  palavras(el.querySelector('.bloco'),lt,0.25);
};
CENA_FN.noite=(el,lt,d,c)=>{
  const tela=el.querySelector('.tela'), rel=el.querySelector('.rel'), glow=el.querySelector('.glowv'); const n=EI(P(lt,0.5,1.4));
  rel.style.color=`rgb(${245+10*n},${245-186*n},${247-199*n})`; rel.style.opacity=1-0.35*n;
  glow.style.opacity=0.55*n; el.querySelector('.fone').style.filter=`brightness(${1-0.25*n})`;
  palavras(el.querySelector('.bloco'),lt,0.25);
};
CENA_FN.ajustes=(el,lt,d,c)=>{
  palavras(el.querySelector('.bloco'),lt,0.1);
  const box=el.querySelector('.ajustes'); const p=E(P(lt,0.35,0.9)); box.style.opacity=p; box.style.transform=`translateY(${(1-p)*60}px)`;
  const full="Ajustes  >  Em Espera"; const nch=Math.floor(C((lt-0.8)/1.1)*full.length);
  box.querySelector('.tx').textContent=full.slice(0,nch); box.querySelector('.cur').style.opacity=(Math.floor(lt*3)%2)?0:1;
};
"""

CENAS = [
    dict(tipo="titulo", dur=2.8, html=cena_titulo("VOCÊ SABIA?", [("Seu iPhone vira|*um relógio de mesa*", "")], top=780)),
    dict(tipo="fone", dur=4.0, nopush=True, html=fone(RELOGIO) + legenda("No carregador,|*deitado de lado*")),
    dict(tipo="widgets", dur=3.2, nopush=True, html=fone(RELOGIO + WIDGETS.replace('class="wid"', 'class="wid" style="transform:translateX(110%)"'))
         + legenda("Relógio, fotos|*ou widgets*")),
    dict(tipo="noite", dur=3.0, nopush=True,
         html='<div class="glowv" style="position:absolute;left:0;right:0;top:700px;height:760px;opacity:0;'
              'background:radial-gradient(ellipse at 50% 50%,rgba(255,59,48,.35),transparent 65%)"></div>'
              + fone(RELOGIO) + legenda("À noite,|*tudo em vermelho*")),
    dict(tipo="ajustes", dur=3.0, sweep=True,
         html=f'<div class="txt bloco" style="top:620px">{palavras("Para ativar")}</div>'
              '<div class="ajustes"><span class="tx"></span><span class="cur"></span></div>'
              f'<div class="txt" style="top:1080px"><div class="ln peq">Funciona no iOS 17 ou posterior</div></div>'),
    dict(tipo="fim", dur=3.8, sweep=True, html=cena_fim([("Salve para testar|*hoje à noite*", "med"),
                                                          ("iPhones com garantia e envio|para todo o Brasil", "peq"),
                                                          ("Chame no WhatsApp, link da bio", "peq cta")])),
]

if __name__ == "__main__":
    saida = os.path.join(ROOT, "posts", "2026-12-08", "foni_reel_0830_vocesabia_em_espera.mp4")
    dur, refs = gerar(CENAS, saida, EXTRA, quadros_ref=(2.2, 3.2, 5.5, 8.0, 11.0, 13.6, 16.0, 19.0), ref_dir=REF)
    shutil.copy(refs[0], saida.replace(".mp4", "_capa.jpg"))
    print(saida, f"{dur:.1f}s", refs)
