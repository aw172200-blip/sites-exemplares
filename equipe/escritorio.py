"""Gera o escritório (equipe/escritorio.html) a partir de equipe/diario/*.json. Dia mais novo em cima."""
import html, json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
e = html.escape

def cartao(t):
    ok = t['status'] == 'entregou'
    provas = ''.join(f'<a href="{e(i)}" target="_blank"><img src="{e(i)}" alt="Prova do trabalho de {e(t["agente"])}" loading="lazy"></a>' for i in t.get('imagens', []))
    texto = f'<details open><summary>O que foi entregue</summary><pre>{e(t["texto"])}</pre></details>' if t.get('texto') else ''
    return (f'<article><header><h3>{e(t["agente"])}</h3><span class="{"sim" if ok else "nao"}">{"Entregou" if ok else "Não entregou"}</span></header>'
            f'<p class="servico">{e(t["servico"])}</p><p><b>Tarefa:</b> {e(t["tarefa"])}</p>{texto}{provas}<p><b>Próximo passo:</b> {e(t["proximo"])}</p></article>')

dias = ''
for arq in sorted((AQUI / 'diario').glob('*.json'), reverse=True):
    d = json.loads(arq.read_text(encoding='utf-8'))
    a, m, dd = d['data'].split('-')
    dias += f'<section><h2>{dd}/{m}/{a}</h2><div class="sala">{"".join(cartao(t) for t in d["tarefas"])}</div></section>'

(AQUI / 'escritorio.html').write_text(f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Escritório da equipe</title>
<meta name="claude:search" content="Diário de trabalho da equipe de agentes: o que cada um ficou de fazer no dia, o que entregou, com provas, e o próximo passo. Cartões por agente, para os serviços de sites e de vídeos.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,800&display=swap">
<style>
/* um bloco por dia, um cartão por tarefa */
:root{{--fundo:#101c2b;--caixa:#1b2d44;--texto:#f3efe6;--sim:#7ee2a0;--nao:#ff9f8a;--titulo:"Bricolage Grotesque",system-ui,sans-serif;color-scheme:dark}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:var(--fundo);color:var(--texto);font:16px/1.5 var(--titulo);padding:24px 16px}}
main{{max-width:1100px;margin:0 auto}}h1{{font-size:clamp(28px,6vw,44px);line-height:1.05}}h2{{margin:28px 0 12px;font-size:22px}}
.sala{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;align-items:start}}
article{{background:var(--caixa);border-radius:24px;padding:20px;display:grid;gap:10px;min-width:0}}
article header{{display:flex;justify-content:space-between;align-items:center;gap:10px}}h3{{font-size:21px}}
.sim,.nao{{border-radius:12px;padding:4px 10px;font-weight:800;font-size:13px;color:#10140f}}.sim{{background:var(--sim)}}.nao{{background:var(--nao)}}
.servico{{opacity:.75;font-size:14px}}img{{width:100%;border-radius:14px;display:block}}
pre{{white-space:pre-wrap;font:14px/1.5 var(--titulo);background:var(--fundo);border-radius:14px;padding:12px;margin-top:8px}}summary{{cursor:pointer}}
</style></head><body><main><h1>Escritório da equipe</h1><p>Sem prova, conta como não entregue.</p>{dias}</main></body></html>
''', encoding='utf-8')
print('OK escritorio.html')
