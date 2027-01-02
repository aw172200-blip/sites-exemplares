"""Monta os modelos da Galeria Sites Natal: base.html + modelos.py -> galeria/<slug>/index.html (um arquivo só).
Uso: python3 galeria/montar.py   Depois: node galeria/fotografar.js (atualiza as capas)."""
import html, pathlib, sys
from urllib.parse import quote
AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI / 'fonte'))
from modelos import MODELOS, mapa

base = (AQUI / 'fonte' / 'base.html').read_text(encoding='utf-8')
def peca_galeria(arquivo, nome):
    """Foto comum, ou vídeo tocando quando o nome começa com "filme:"."""
    if arquivo.startswith('filme:'):
        f = arquivo.split(':')[1]
        meio = f'<video muted loop playsinline preload="none" poster="midia/{f}.jpg" src="midia/{f}.mp4" aria-label="{nome}"></video>'
    else:
        meio = f'<img src="midia/{arquivo}.webp" alt="{nome}" loading="lazy">'
    return f'<button data-foto>{meio}<span>{nome}</span></button>'

for m in MODELOS:
    e = html.escape
    t = {
        'CREDITO': m.get('credito', 'Fotos e vídeos ilustrativos: Pexels.'), 'TITULO': m['titulo'], 'RAMO': m['ramo'], 'NOME': m['nome'], 'MENU': m['menu'], 'CTA': m['cta'], 'CTA_CURTO': m['cta_curto'],
        'FONTES': m['fontes'], 'ICONE': quote(m['icone']), 'CSS': m['css'], 'JS': m.get('js', ''), 'HERO': m['hero'], 'SERVICOS': m['servicos'],
        'H_VALORES': m['h_valores'], 'VALORES': ''.join(f'<li><b>{e(v)}</b><span>a combinar</span></li>' for v in m['valores']),
        'H_GALERIA': m['h_galeria'], 'TRES': 'fotos tres' if len(m['fotos']) == 3 else 'fotos', 'FOTOS': ''.join(peca_galeria(a, e(b)) for a, b in m['fotos']),
        'VIVO': '<section class="vivo" id="vivo"><div class="wrap dupla"><h2>{1}</h2><div class="quadro" aria-hidden="true"><video class="filme" id="ida" muted loop playsinline preload="none" poster="midia/cena.jpg" src="midia/cena-ida.mp4"></video><video class="filme" id="volta" muted loop playsinline preload="none" src="midia/cena-volta.mp4"></video></div></div></section>'.format(*m['vivo']),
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

# Prompt pronto de cada modelo: galeria/prompts/<slug>.md (para ler) e galeria/prompts.js (para a tela de edição).
import json
CENA = {'porta-aberta': ('portas que se abrem e a rolagem leva até a cadeira; botão com brilho de lâmina', 'Cadeira ou salão de frente, cortes e barbas feitos'),
        'prato-do-dia': ('trocar o prato muda a cor do site; botão que se enche como molho', 'Cardápio e três pratos vistos de cima'),
        'sala-de-luz': ('bolhas e brilhos sobre o vídeo, e a luz muda com o turno; botão com claridade que segue o toque', 'Procedimentos de perto (mãos e produtos), recepção e equipe autorizada'),
        'lanchonete': ('o hambúrguer se abre na rolagem e trocar a aba muda a cor do site; botão em forma de pão', 'Cardápio, lanches de perto e a chapa funcionando'),
        'arara': ('a arara balança e a peça tocada vira destaque; botão em forma de etiqueta', 'Cinco peças inteiras em fundo liso e a loja por dentro')}
# Paletas de criação: cada uma tem 3 cores. 1ª = chamativa (puxa a compra), 2ª e 3ª = apoio e base. Sem mais que 3 cores de destaque.
PALETAS = {
    'porta-aberta': [
        ('Padrão da casa', '#1ea855', '#e6b25f', '#1a100a'),
        ('Vinho barbeiro', '#e63e2e', '#f4efe6', '#17120f'),
        ('Azul barbeiro', '#2f7fd1', '#f4efe6', '#101a2b'),
        ('Aço e navalha', '#1ea855', '#c9cfd4', '#141618'),
    ],
    'prato-do-dia': [
        ('Padrão da casa', '#1ea855', '#ffc857', '#8c1f14'),
        ('Forno e brasa', '#ff7a1a', '#fff1d6', '#3d1a0e'),
        ('Folha verde', '#ffc857', '#e8f5e9', '#1e4d2b'),
        ('Açaí', '#ffb3c7', '#ffc857', '#4b1a5a'),
    ],
    'lanchonete': [
        ('Padrão da chapa', '#1ea855', '#ffc21a', '#2a1209'),
        ('Brasa', '#ff7a1a', '#fff1d6', '#3d1a0e'),
        ('Vermelho pastel', '#ffc21a', '#fff1e8', '#9a0c22'),
        ('Noite', '#ffd84d', '#7ee0d0', '#0b2a3f'),
    ],
    'sala-de-luz': [
        ('Padrão spa', '#ffc7b5', '#195853', '#0f3f3c'),
        ('Menta', '#5ff09a', '#d8f7e4', '#0b2f2c'),
        ('Bege e ouro', '#d9a86c', '#f5ebe0', '#3a2a22'),
        ('Marinho e rosa', '#ff8fab', '#e7f0ff', '#1b2c55'),
    ],
    'arara': [
        ('Padrão da loja', '#ffb48f', '#28407a', '#1b2c55'),
        ('Verde vestido', '#1ea855', '#ff5d6c', '#0f2a24'),
        ('Preto e amarelo', '#ffd84d', '#f4f4f4', '#111111'),
        ('Vermelho vestido', '#ff4d4d', '#fff1e8', '#2a0f14'),
    ],
}
prompts = {}
(AQUI / 'prompts').mkdir(exist_ok=True)
for m in MODELOS:
    cena, fotos = CENA[m['slug']]
    prompts[m['slug']] = f"""# Criar site com o modelo {m['titulo']} ({m['ramo']})

Monte o site desta empresa a partir de galeria/{m['slug']}/, seguindo o CLAUDE.md do projeto.
Mantenha a cena do modelo: {cena}. Botões magnéticos no mouse e no toque.

## Informações da empresa (preencher)
Nome:
Bairro:
Endereço:
Horários de segunda a domingo:
Instagram:
Link do Google Maps:
Cores da marca:
Serviços ou produtos, com preço:
-
-
-
Diferenciais que a empresa confirma:

## Anexos (arrastar para o chat)
[ ] Logo
[ ] Prints do Instagram
[ ] Prints do Google (endereço, horário, avaliações)
[ ] Cardápio ou tabela de preços
[ ] Fachada e ambiente
[ ] Fotos do modelo: {fotos}

## Regras
- Não inventar dado. O que faltar fica "a combinar". Sem horário confirmado, tirar o aviso de aberto e a tabela de exemplo.
- Avaliação só com texto e nome reais. Sem ela, tirar a linha abaixo das estrelas.\n- Botões, categorias e endereço com ícone, e fundo em movimento.
- Foto de exemplo só se faltar a da empresa, com o aviso "Imagem ilustrativa".
- Manter a marca DEMONSTRAÇÃO e o WhatsApp da empresa mascarado.
- Paleta: usar só as 3 cores escolhidas acima (chamativa para comprar, e duas de apoio). Não criar outras cores de destaque. Texto do botão escuro se a chamativa for clara, e conferir o contraste.
- Conferir no celular e no computador antes de mostrar. Publicar só com o sim do Everton.
"""
    (AQUI / 'prompts' / f"{m['slug']}.md").write_text(prompts[m['slug']], encoding='utf-8')
paletas = {k: [{'nome': n, 'cores': [a, b, c]} for n, a, b, c in v] for k, v in PALETAS.items()}
(AQUI / 'prompts.js').write_text('window.PROMPTS=' + json.dumps(prompts, ensure_ascii=False) + ';\nwindow.PALETAS=' + json.dumps(paletas, ensure_ascii=False) + ';\n', encoding='utf-8')
