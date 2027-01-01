"""Monta os modelos da Galeria Sites Natal: base.html + modelos.py -> galeria/<slug>/index.html (um arquivo só).
Uso: python3 galeria/montar.py   Depois: node galeria/fotografar.js (atualiza as capas)."""
import html, pathlib, sys
from urllib.parse import quote
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / 'fonte'))
from modelos import MODELOS, mapa

base = (AQUI / 'fonte' / 'base.html').read_text(encoding='utf-8')
for m in MODELOS:
    e = html.escape
    t = {
        'TITULO': m['titulo'], 'RAMO': m['ramo'], 'NOME': m['nome'], 'MENU': m['menu'], 'CTA': m['cta'], 'CTA_CURTO': m['cta_curto'],
        'FONTES': m['fontes'], 'ICONE': quote(m['icone']), 'CSS': m['css'], 'JS': m.get('js', ''), 'HERO': m['hero'], 'SERVICOS': m['servicos'],
        'H_VALORES': m['h_valores'], 'VALORES': ''.join(f'<li><b>{e(v)}</b><span>a combinar</span></li>' for v in m['valores']),
        'H_GALERIA': m['h_galeria'], 'TRES': 'fotos tres' if len(m['fotos']) == 3 else 'fotos', 'FOTOS': ''.join(f'<button data-foto><img src="midia/{a}.webp" alt="{e(b)}" loading="lazy"><span>{e(b)}</span></button>' for a, b in m['fotos']),
        'VIVO': '<section class="vivo" id="vivo"><div class="quadro"><video muted loop playsinline preload="none" poster="midia/{0}.jpg" src="midia/{0}.mp4" aria-hidden="true"></video><h2>{1}</h2></div></section>'.format(*m['vivo']),
        'H_COMO': m['h_como'], 'PASSOS': ''.join(f'<li><b>{e(a)}</b><p>{e(b)}</p></li>' for a, b in m['passos']),
        'FAQ': ''.join(f'<details><summary>{e(a)}</summary><p>{e(b)}</p></details>' for a, b in m['faq']),
        'MAPA': mapa(), 'LETREIRO': ''.join(f'<span aria-hidden="true" style="--i:{i}">{c}</span>' for i, c in enumerate(m['nome'])),
    }
    s = base
    for k in ('CSS', 'JS', 'HERO', 'SERVICOS'):
        s = s.replace('{{' + k + '}}', t.pop(k))
    for k, v in t.items():
        s = s.replace('{{' + k + '}}', v)
    assert '{{' not in s, s[s.index('{{'):][:60]
    d = AQUI / m['slug']; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(s, encoding='utf-8')
    print('OK', d.name, len(s) // 1024, 'KB')
