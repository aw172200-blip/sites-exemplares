"""Gera a prévia de um restaurante a partir do modelo + config/<slug>.json.

Uso:
  python3 build.py config/bunker.json              # só aceita fotos em alta qualidade
  python3 build.py config/bunker.json --rascunho   # revisão interna: aceita foto menor, com aviso no código

Saída: /home/claude/sites-exemplares/<slug>/index.html (+ og.jpg)
Não publica nada: só escreve os arquivos.

Padrão de imagem (regra do projeto, CLAUDE.md seção 2):
  capa, galeria, cardápio e "Onde fica": lado menor de pelo menos 1080 px
  logo: pelo menos 512 px
"""
import base64
import html
import io
import json
import pathlib
import sys
from urllib.parse import quote

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent
REPO = pathlib.Path('/home/claude/sites-exemplares')

MIN_FOTO = 1080   # lado menor, px: capa, galeria, cardápio, onde fica
MIN_LOGO = 512    # lado menor, px: logo


def uri_webp(caminho, tamanho=None, qualidade=78):
    im = Image.open(ROOT / caminho).convert('RGB')
    if tamanho:
        im = im.resize(tamanho, Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=qualidade, method=6)
    return 'data:image/webp;base64,' + base64.b64encode(buf.getvalue()).decode()


ICONES = {
    'hamburguer': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="hb-topo" d="M3.5 10.5a8.5 7 0 0 1 17 0z"/><rect class="hb-tomate" x="4" y="11.6" width="16" height="1.8" rx=".9"/><rect class="hb-carne" x="4" y="13.7" width="16" height="2.2" rx="1.1"/><path class="hb-base" d="M3.5 16.6h17v.9a2.5 2.5 0 0 1-2.5 2.5h-12a2.5 2.5 0 0 1-2.5-2.5z"/></svg>',
    'batata': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><g class="bt-fritas"><path d="M7 10.5l1.4-5.5M10.5 10.5V3.5M14 10.5l-.3-6.2M17 10.5l1.3-4.6"/></g><path d="M4.5 10.5h15l-1.8 10a1.2 1.2 0 0 1-1.2 1H7.5a1.2 1.2 0 0 1-1.2-1z"/><path d="M8.5 14.5h7"/><g class="bt-sal"><circle cx="6.5" cy="5.5" r=".7" fill="currentColor" stroke="none"/><circle cx="10" cy="3.2" r=".7" fill="currentColor" stroke="none"/><circle cx="13.6" cy="4.8" r=".7" fill="currentColor" stroke="none"/><circle cx="17" cy="2.6" r=".7" fill="currentColor" stroke="none"/><circle cx="12" cy="1.6" r=".7" fill="currentColor" stroke="none"/></g></svg>',
    'copo': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="bb-liquido" d="M5.9 9.5h12.2l-1.1 10.1a2 2 0 0 1-2 1.8H9a2 2 0 0 1-2-1.8z" fill="currentColor" fill-opacity=".35" stroke="none"/><rect class="bb-gelo" x="8" y="10.6" width="3.4" height="3.4" rx=".8"/><rect class="bb-gelo" x="12.6" y="11.2" width="3" height="3" rx=".8"/><path d="M5.5 7h13l-1.3 13.3a2.2 2.2 0 0 1-2.2 2H9a2.2 2.2 0 0 1-2.2-2z"/><path class="bb-gota" d="M12 1.6c0 0-1.2 1.5-1.2 2.3a1.2 1.2 0 0 0 2.4 0c0-.8-1.2-2.3-1.2-2.3z" fill="currentColor" stroke="none"/></svg>',
    'menu': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 5.5c2.6-.9 5.4-.7 9 1.3 3.6-2 6.4-2.2 9-1.3v13c-2.6-.9-5.4-.7-9 1.3-3.6-2-6.4-2.2-9-1.3z"/><path d="M11.5 6.8v13"/></svg>',
    'zap': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M4 20.2l1.2-3.7A8.5 8.5 0 1 1 8 19z"/><path d="M9 9.5c.3 2 2.2 4 4.3 4.6l1.1-1.2 1.6.9-.6 1.4c-2.9.3-6.8-3.4-6.6-6.2z"/></svg>',
    'pin': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-6.5-6-6.5-11.2a6.5 6.5 0 0 1 13 0C18.5 15 12 21 12 21z"/><circle cx="12" cy="9.8" r="2.4"/></svg>',
    'ig': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
}


def esc(t):
    return html.escape(t, quote=True)


def conferir_fotos(cfg):
    """Devolve a lista de fotos abaixo do padrão, com o tamanho de cada uma."""
    problemas = []
    exigencias = [('logo', cfg['fotos']['logo'], MIN_LOGO)]
    exigencias += [('capa', cfg['fotos']['capa'], MIN_FOTO)]
    exigencias += [('galeria', f, MIN_FOTO) for f in cfg['fotos']['galeria']]
    exigencias += [('onde fica', f, MIN_FOTO) for f in cfg['fotos']['onde_fica']]
    for cat in cfg['cardapio']:
        if cat.get('foto'):
            exigencias.append(('cardápio', cfg['fotos'][cat['foto']], MIN_FOTO))
    vistos = set()
    for papel, caminho, minimo in exigencias:
        if caminho in vistos:
            continue
        vistos.add(caminho)
        w, h = Image.open(ROOT / caminho).size
        if min(w, h) < minimo:
            problemas.append(f'{papel}: {caminho} tem {w}x{h} px (mínimo {minimo} no lado menor)')
    return problemas


def main(caminho_cfg, rascunho=False):
    cfg = json.loads((ROOT / caminho_cfg).read_text(encoding='utf-8'))
    slug = cfg['slug']
    cores = cfg['cores']

    problemas = conferir_fotos(cfg)
    if problemas and not rascunho:
        print('FOTOS ABAIXO DO PADRÃO. Pedir o original ao dono antes de montar o site:')
        for p in problemas:
            print('  - ' + p)
        print('Para só revisar o layout, rodar de novo com --rascunho.')
        sys.exit(1)

    logo = uri_webp(cfg['fotos']['logo'], qualidade=90)
    capa = uri_webp(cfg['fotos']['capa'], (540, 960))

    # cardápio: preço grande quando público, "a combinar" quando não
    blocos = []
    for cat in cfg['cardapio']:
        foto = ''
        if cat.get('foto'):
            foto_uri = uri_webp(cfg['fotos'][cat['foto']], (540, 340))
            foto = f'<img class="cat-foto" src="{foto_uri}" alt="Foto real da cozinha da {esc(cfg["nome"])}" loading="lazy">'
        desc = f'<p class="desc">{esc(cat["descricao"])}</p>' if cat.get('descricao') else ''
        itens = []
        for it in cat['itens']:
            if it.get('preco'):
                valor = str(it['preco']).strip()
                if not valor.startswith('R$'):
                    valor = 'R$ ' + valor
                preco = f'<span class="preco">{esc(valor)}</span>'
            else:
                preco = '<span class="preco a-combinar">a combinar</span>'
            itens.append(f'<li><span class="item-nome">{esc(it["nome"])}</span>{preco}</li>')
        icone = f'<span class="icone">{ICONES[cat["icone"]]}</span>' if cat.get('icone') in ICONES else ''
        blocos.append(
            f'<article class="cat">{foto}<h3>{esc(cat["categoria"])}{icone}</h3>{desc}'
            f'<ul class="itens">{"".join(itens)}</ul></article>'
        )

    galeria = []
    for i, f in enumerate(cfg['fotos']['galeria'], 1):
        uri = uri_webp(f, (540, 960))
        galeria.append(
            f'<figure><img src="{uri}" alt="Foto real da cozinha da {esc(cfg["nome"])}, {i} de {len(cfg["fotos"]["galeria"])}" loading="lazy">'
            f'<figcaption>Foto real da cozinha</figcaption></figure>'
        )

    onde = []
    for f in cfg['fotos']['onde_fica']:
        uri = uri_webp(f, (540, 960))
        onde.append(f'<img src="{uri}" alt="Foto real da {esc(cfg["nome"])}" loading="lazy">')

    faq = ''.join(
        f'<details><summary>{esc(item["p"])}</summary><p>{esc(item["r"])}</p></details>'
        for item in cfg['faq']
    )

    cores_css = ' '.join(f'--{k}: {v};' for k, v in cores.items())

    pendencias = (
        'Pendências: ' + cfg['horario']['fontes'] +
        ' Preços não públicos. Foto de fachada não encontrada.'
    )
    if problemas:
        pendencias += ' RASCUNHO, fotos abaixo do padrão: ' + '; '.join(problemas) + '.'

    trocas = {
        '{{TITULO}}': esc(f'{cfg["nome"]} · {cfg["local"]} · Prévia demonstrativa'),
        '{{DESCRICAO}}': esc(f'Prévia demonstrativa de site para {cfg["nome"]}, {cfg["local"]}. Cardápio, endereço e pedido pelo WhatsApp.'),
        '{{LOGO}}': logo,
        '{{CAPA}}': capa,
        '{{NOME}}': esc(cfg['nome']),
        '{{TAGLINE}}': esc(cfg['tagline']),
        '{{LOCAL}}': esc(cfg['local']),
        '{{NOTA}}': esc(cfg['nota']),
        '{{AVALIACOES}}': str(cfg['avaliacoes']),
        '{{HORARIO}}': esc(cfg['horario']['texto_site']),
        '{{ENDERECO}}': esc(cfg['endereco']),
        '{{MAPS_URL}}': esc(cfg['maps_url']),
        '{{INSTAGRAM}}': esc(cfg['instagram']),
        '{{INSTAGRAM_URL}}': esc(cfg['instagram_url']),
        '{{CORES_CSS}}': cores_css,
        '{{CARDAPIO}}': ''.join(blocos),
        '{{GALERIA}}': ''.join(galeria),
        '{{ONDE_FOTOS}}': ''.join(onde),
        '{{FAQ}}': faq,
        '{{ICON_HAMB}}': ICONES['hamburguer'],
        '{{ICON_MENU}}': ICONES['menu'],
        '{{ICON_ZAP}}': ICONES['zap'],
        '{{ICON_IG}}': ICONES['ig'],
        '{{ICON_PIN}}': ICONES['pin'],
        '{{MAPA_EMBED}}': esc('https://www.google.com/maps?q=' + quote(cfg['endereco'] + ', Brasil') + '&output=embed'),
    }

    modelo = (ROOT / 'template.html').read_text(encoding='utf-8')
    saida = modelo
    for k, v in trocas.items():
        saida = saida.replace(k, v)
    # pendências aparecem só no comentário do código, como combinado
    saida = saida.replace('<!--\n  MODELO DE RESTAURANTE', '<!--\n  ' + esc(pendencias) + '\n  MODELO DE RESTAURANTE', 1)

    if '{{' in saida:
        sobras = sorted(set(part.split('}}')[0] for part in saida.split('{{')[1:]))
        raise SystemExit(f'Marcadores sem preencher: {sobras}')

    destino = REPO / slug
    destino.mkdir(parents=True, exist_ok=True)
    (destino / 'index.html').write_text(saida, encoding='utf-8')

    # imagem de compartilhamento: recorte da capa, 1200x630, real e existente no repositório
    og = Image.open(ROOT / cfg['fotos']['capa']).convert('RGB')
    w, h = og.size
    altura = int(w * 630 / 1200)
    topo = max(0, int(h * 0.30))
    og = og.crop((0, topo, w, min(h, topo + altura))).resize((1200, 630), Image.LANCZOS)
    og.save(destino / 'og.jpg', 'JPEG', quality=85)

    aviso = ' (RASCUNHO: fotos abaixo do padrão)' if problemas else ''
    print(f'OK{aviso}: {destino / "index.html"} ({(destino / "index.html").stat().st_size // 1024} KB)')


if __name__ == '__main__':
    args = sys.argv[1:]
    rascunho = '--rascunho' in args
    arquivos = [a for a in args if not a.startswith('--')]
    main(arquivos[0] if arquivos else 'config/bunker.json', rascunho=rascunho)
