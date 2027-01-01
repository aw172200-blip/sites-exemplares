"""Reunião da equipe: envia a mesma pergunta ao Gemini e ao ChatGPT e grava as respostas na nota do dia.
Uso: python3 equipe/reuniao.py "O que vamos fazer hoje?"
As chaves ficam no ambiente 'sites-natal' (o proxy as acrescenta); nunca gravar chave aqui."""
import datetime, json, pathlib, sys, urllib.request
from zoneinfo import ZoneInfo

AQUI = pathlib.Path(__file__).resolve().parent
AGENTES = {
    'Gemini': ('https://generativelanguage.googleapis.com/v1beta/openai/chat/completions', 'gemini-3.5-flash',
               'Você cuida de imagens e vídeos ilustrativos.'),
    'ChatGPT': ('https://api.openai.com/v1/chat/completions', 'gpt-6-luna',
                'Você cuida dos textos dos sites e de ideias de oferta.'),
}

def perguntar(url, modelo, sistema, pergunta):
    corpo = json.dumps({'model': modelo, 'messages': [{'role': 'system', 'content': sistema}, {'role': 'user', 'content': pergunta}]}).encode()
    pedido = urllib.request.Request(url, corpo, {'Content-Type': 'application/json', 'Authorization': 'Bearer proxy-injected'})
    with urllib.request.urlopen(pedido, timeout=120) as r:
        return json.load(r)['choices'][0]['message']['content'].strip()

def main():
    pergunta = ' '.join(sys.argv[1:]).strip()
    if not pergunta:
        sys.exit('Escreva a pergunta: python3 equipe/reuniao.py "..."')
    hoje = datetime.datetime.now(ZoneInfo('America/Fortaleza')).date().isoformat()
    notas = sorted(p for p in (AQUI / 'reunioes').glob('2*.md'))
    base = (AQUI / 'README.md').read_text(encoding='utf-8') + '\n\n' + (notas[-1].read_text(encoding='utf-8') if notas else '')
    saida = [f'\n## Pergunta: {pergunta}\n']
    for nome, (url, modelo, papel) in AGENTES.items():
        sistema = f'Você é o agente {nome} da equipe Sites Natal, em Natal/RN. {papel} Responda em português simples, curto, só sobre a sua área. Não invente dados.\n\n{base}'
        try:
            resposta = perguntar(url, modelo, sistema, pergunta)
        except Exception as erro:  # um agente fora do ar não derruba a reunião
            resposta = f'Sem resposta ({erro}).'
        saida.append(f'**{nome}:** {resposta}\n')
    nota = AQUI / 'reunioes' / f'{hoje}.md'
    antes = nota.read_text(encoding='utf-8') if nota.exists() else f'# Reunião {hoje}\n'
    nota.write_text(antes + '\n' + '\n'.join(saida), encoding='utf-8')
    print('\n'.join(saida))

main()
