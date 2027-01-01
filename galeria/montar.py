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
        'TITULO': m['titulo'], 'RAMO': m['ramo'], 'NOME': m['nome'], 'MENU': m['menu'], 'CTA': m['cta'], 'CTA_CURTO': m['cta_curto'],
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
        'arara': ('a arara balança e a peça tocada vira destaque; botão em forma de etiqueta', 'Cinco peças inteiras em fundo liso e a loja por dentro')}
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
- Conferir no celular e no computador antes de mostrar. Publicar só com o sim do Everton.
"""
    (AQUI / 'prompts' / f"{m['slug']}.md").write_text(prompts[m['slug']], encoding='utf-8')
(AQUI / 'prompts.js').write_text('window.PROMPTS=' + json.dumps(prompts, ensure_ascii=False) + ';\n', encoding='utf-8')
