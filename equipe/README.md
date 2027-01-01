# Equipe (uma só, para os dois serviços)

Serviços: **Sites** (Sites Natal) e **Vídeos**. Tarefas e registros de cada serviço ficam separados.

**Este repositório é público.** Não escrever aqui chave, telefone, e-mail, nome de cliente sem autorização nem dado particular.

## Funções (o diretor define antes de qualquer trabalho)

| Agente | Em Sites | Em Vídeos | Situação |
| --- | --- | --- | --- |
| Claude (diretor) | distribui as tarefas, programa o site e o modelo, confere e junta tudo | distribui as tarefas, edita por código, confere | ativo |
| Gemini | imagens, textos do site, cardápio e ofertas | roteiro, cenas e capa | texto ativo; imagem recusada por cota |
| Muse | criação; apoio em WhatsApp e Instagram (só com o sim do Everton) | narração dos vídeos e edição | chave aceita; falta configurar pagamento na conta da Meta |

## Rotina

1. Ler este arquivo, o `CLAUDE.md` e o diário anterior.
2. O diretor dá uma tarefa por agente, para cada serviço em andamento, antes de criar site ou modelo.
3. No fim do dia, cada tarefa é registrada em `diario/AAAA-MM-DD.json` com prova (imagem, texto ou commit).
4. Sem prova, conta como "não entregou": o diretor anota o motivo e dá a próxima tarefa.
5. `python3 equipe/escritorio.py` atualiza o escritório (`escritorio.html`).

Regras: nada inventado sobre empresa; imagem gerada leva "Imagem ilustrativa"; publicar, enviar ou gastar só com o sim do Everton.
Perguntar à equipe: `python3 equipe/reuniao.py "sua pergunta"` (sessão no ambiente `sites-natal`).

O ChatGPT saiu da programação em 01/01/2027 (conta sem crédito). Grok é uma opção a avaliar.
