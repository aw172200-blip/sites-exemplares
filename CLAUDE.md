# Sites Natal: regras do projeto

Prévias de site para empresas de Natal/RN. Cada site fica em `<slug>/index.html`, um arquivo só, em HTML, CSS e JS puros, português do Brasil. Aplique tudo abaixo em **todo site novo ou alterado, sem esperar o Everton pedir**. Na dúvida entre este arquivo e um plugin, vale este arquivo.

## 1. Ordem de uso dos plugins

| Etapa | Ferramenta | Como usar aqui |
| --- | --- | --- |
| 1. Criação | **Hallmark** (`/hallmark:hallmark`) | Direção visual de todo site novo. Em site que já existe, só `redesign` ou `audit`, e só quando pedido. |
| 1. Criação | **Astryx** (comando `astryx`) | Só em projeto React 19+. Nos sites em HTML puro, não converter para React: no máximo consultar como referência. Se faltar o comando: `npm i -g @astryxdesign/cli`. |
| 2. Componentes | **21st.dev** | Navegar e estudar é livre, sem login. **Copiar código ainda exige login do Everton:** até lá, só estudar a ideia e escrever do zero em HTML/CSS. |
| 3. Detalhe animado | **Hairline** (`/hairline-create`, `/hairline-adopt`) | No máximo uma figura de linha por site, ligada ao negócio (navalha, poste de barbeiro, buggy), nas cores da marca. |
| 4. Revisão final | **Unslop** (`/unslop:unslop`) | Auditoria com o site pronto, antes dos screenshots finais. |

### Skills web designer (`SKILLS-WEB-DESIGNER.md`)

Usar junto com o modelo oficial da seção 2, na mesma ordem das etapas acima:

| Etapa | Ferramenta | Onde fica | Como usar aqui |
| --- | --- | --- | --- |
| 1. Criação | **frontend-design** (Anthropic, Apache-2.0) | `.claude/skills/frontend-design` | Direção estética e tipografia, sem cara de template. Vale junto com a paleta 60/30/10 da seção 4. |
| 1. Criação | **shadcn MCP** (MIT) | `.mcp.json` | Consulta de componentes prontos. Nos sites em HTML puro, só como referência, sem converter para React. |
| 2. Componentes | **Magic MCP / 21st.dev** | ainda não instalado | **PENDENTE: exige chave do Everton.** Até lá, pular e avisar. Os componentes são React: adaptar para HTML/CSS. |
| 4. Revisão | **web-design-guidelines** (Vercel) | `.claude/skills/web-design-guidelines` | Auditoria de acessibilidade e UX, em `file:line`. Roda antes do Unslop. |
| 4. Teste final | **Chrome DevTools MCP** (Apache-2.0) | `.mcp.json` | Abre o site, vê erro de console e rede e confere o resultado antes dos screenshots. |

- Se um plugin pedir login ou chave, parar e chamar o Everton. Nunca inventar chave nem gravar chave no repositório.
- Fontes oficiais e comandos: `PLUGINS-DESIGN.md`.

### Quando o plugin contraria a casa

- Hallmark e Unslop cortam brilho, selo e efeito em excesso. Manter os hacks e o motion das seções 5 e 6, concentrados em um ou dois momentos do site.
- Nenhum plugin pode remover a proteção DEMONSTRAÇÃO, o WhatsApp mascarado, as estrelas do hero, a paleta da marca ou a ordem das seções.
- Aceitar sempre as correções de contraste, foco do teclado, celular, `prefers-reduced-motion` e dado inventado.

## 2. Modelo oficial Sites Natal

Ordem das seções (barbearia):

1. Faixa "EXEMPLAR DEMONSTRATIVO" e navbar fixa com logo
2. Hero enxuto: estrelas, nome, frase curta, local e horário, Instagram e botão de agendamento, tudo na primeira tela
3. Unidades, quando houver mais de uma
4. Nossos serviços: cards compactos, cada um com imagem
5. Nossos serviços e valores
6. Avaliações reais, quando houver
7. Galeria
8. Como agendar, em 3 passos
9. Dúvidas frequentes
10. Onde fica, com mapa, endereço e horário
11. Footer marcante, com "Site demonstrativo criado por Everton — Sites Natal"

Em passeios e buggy: "Passeios" no lugar de serviços, "Qual passeio combina com você?" e "Como reservar" no lugar de "Como agendar".

Sempre: WhatsApp flutuante, marca d'água DEMONSTRAÇÃO, número de WhatsApp mascarado também no código-fonte e botões que só mostram o aviso de demonstração.

### Dados reais

- Usar só dados públicos do Instagram/Google ou passados pelo Everton. Nunca inventar avaliação, nota, preço, horário, endereço, equipe ou número.
- O que não for público fica "a combinar".
- Avaliação só com texto e nome reais. Sem nota confirmada, as estrelas são decorativas: não escrever nota nem quantidade.
- **Imagens em alta qualidade, sempre:** capa, galeria, cardápio e "Onde fica" com o lado menor de pelo menos 1080 px; logo com pelo menos 512 px. Foto menor não vai para site publicado: pedir o original ao dono. Não aumentar imagem pequena para fingir qualidade. O `build.py` recusa foto abaixo desse padrão; só um rascunho de revisão pode passar com `--rascunho`, e nesse caso o aviso fica no topo do código.

## 3. Checklist de detalhes

- [ ] Navbar inteligente: some ao descer, volta ao subir
- [ ] Scrollbar customizada na cor da marca
- [ ] Smooth scroll
- [ ] Logo leva ao topo
- [ ] Favicon próprio
- [ ] Open Graph: título, descrição e imagem, com o arquivo da imagem existindo de verdade no repositório
- [ ] Hover dinâmico em botões e cards
- [ ] Footer marcante
- [ ] 9º detalhe: **A CONFIRMAR com o Everton** (o checklist é de 9, mas só 8 foram passados por escrito; não inventar)

## 4. Paleta 60/30/10

- 60% cor dominante (fundo), 30% secundária (cards e seções), 10% destaque.
- As cores saem da identidade da empresa (logo, Instagram, fachada).
- O destaque é reservado ao botão de ação. Não espalhar em título, borda ou ícone.
- Declarar as cores como variáveis em `:root`.

## 5. Termos de motion

- **Easing**: curva suave, nunca `linear` em entrada de elemento
- **Motion blur**: leve, só em movimento rápido
- **Parallax**: fundo e frente em velocidades diferentes
- **Mask reveal**: texto ou imagem surge por trás de uma máscara
- **Split text**: título entra por palavra ou linha
- **Grain**: textura fina de filme sobre o fundo
- **Glow**: brilho pontual, em um único elemento

Animar só `transform` e `opacity` (blur com moderação), respeitar `prefers-reduced-motion` e manter o conteúdo visível sem JavaScript.

## 6. 10 hacks anti-genérico

Usar os que combinarem com a empresa, não todos à força:

1. Animação ao scrollar
2. Imagem 3D
3. Efeito líquido
4. Card minimalista
5. Scroll diagonal
6. Preço em vidro
7. Vídeo expansivo
8. Sobreposição
9. Efeitos 3D
10. Revelação com o mouse (com alternativa para toque no celular)

## 7. Auditoria antes de entregar

1. Rodar o Unslop.
2. Tirar screenshot em celular (390x844) e computador (1440x900): primeira tela e página inteira.
3. Olhar como cliente exigente: letra cortada, texto quebrado, botão fora da primeira tela, rolagem lateral, contraste, imagem faltando, espaço vazio.
4. Corrigir e tirar de novo.
5. Entregar dizendo, em português simples, quais hacks foram usados, o que ficou "a combinar" e o que não deu para verificar.

## 8. Repositórios de animação

Lista de origem: `ANIMACAO-20-REPOS.md`. Endereços conferidos em 31/12/2026 na página do autor da lista (marcolang.com.br/repositorios-animacao-claude-code) e, nos pacotes, também no npm. Usar **somente** estes endereços. Nome parecido com outro dono não vale.

**Fluxo:** o Claude coordena, a skill orienta e o motor renderiza. Escolher **uma skill e um motor por peça**. Não carregar as 20 de uma vez: três delas (1, 2 e 15) usam o mesmo nome interno, `motion-design`, e uma apaga a outra se forem copiadas juntas para `.claude/skills`.

| # | Repositório oficial | Quando usar | Situação |
| --- | --- | --- | --- |
| 1 | `whaleyxbt/claude-motion` | Revisar os próprios quadros, criar efeitos sonoros por código, simulações 3D | Testado |
| 2 | `howseen-ai/claude-motion-design` | Vídeo em HTML com desfoque de movimento e corte na batida, sem Remotion | Testado |
| 3 | `charlie947/motion-graphics-skills` | Vídeo de lançamento, gráfico animado, exportar Reel, briefing de marca | Testado |
| 4 | `haidrrrry/claude-remotion-skill` | Legenda, cena de apoio e acabamento em Remotion | Testado. Os exemplos prontos precisam de acesso ao Google Fonts |
| 5 | `t3knobox/klik-anim-skill-creation` | Princípios de animação e câmera | **Bloqueado: sem licença.** Não instalar, copiar nem adaptar até o autor publicar uma |
| 6 | `Sunwood-ai-labs/hyperframes-motion-reel-skill` | Reel curto cortado no ritmo, com HyperFrames | Testado. Instruções em japonês |
| 7 | `AbubakrChan/product-launch-motion` | Filme de lançamento de site ou sistema, com cursor e tela viva | Testado. A licença não cobre os filmes de exemplo |
| 8 | `cth9191/animate` | Animação curta ilustrada: papel recortado, pixel, caderno, isométrico | Testado |
| 9 | `iart-ai/motion-design-skills` | Consulta de tipografia, cor, composição e tempo | Validado (só texto) |
| 10 | `nateherkai/herk-edit-kit` | Editar vídeo de pessoa falando: tirar silêncio e erro, cartões prontos | Testado. O corte automático pede FFmpeg 7 ou mais novo |
| 11 | `heygen-com/hyperframes` | **Motor padrão** para HTML virar vídeo | Testado |
| 12 | `remotion-dev/remotion` | Motor para vídeo em React, com muitas versões do mesmo modelo | Testado. Grátis para pessoa física e empresa de até 3 pessoas; acima disso, licença paga |
| 13 | `remotion-dev/skills` | Sempre junto do Remotion | Validado (só texto). Mesma licença do Remotion |
| 14 | `greensock/GSAP` | **Padrão** para rolagem, entrada de texto e linha do tempo nos sites | Testado. Licença própria gratuita, não é MIT |
| 15 | `LottieFiles/motion-design-skill` | Decidir tempo, curva e intenção antes de animar | Validado (só texto) |
| 16 | `frankxai/awesome-motion-design-agent-skills` | Catálogo de referências e auditoria de movimento em site | Testado |
| 17 | `Barty-Bart/motion-graphics` | Imagens de apoio sincronizadas com a fala e efeitos medidos | Testado (cena). O passo de som pede uma música com licença |
| 18 | `199-biotechnologies/motion-dev-animations-skill` | Escrever animação de interface com a biblioteca Motion | Testado |
| 19 | `motiondivision/motion` | Animação de interface em React, ou leve em HTML puro | Testado |
| 20 | `airbnb/lottie-web` | Tocar animação Lottie (`.json`) no site | Testado |

Escolha rápida:

- **Site em HTML puro:** 14 (GSAP). Ícone animado pronto: 20. Auditoria: 16.
- **Vídeo de lançamento de um site:** 7 ou 3, com 11.
- **Reel no ritmo:** 6, com 11.
- **Pessoa falando para a câmera:** 10 ou 17.
- **Vídeo em React, com muitas versões:** 12, com 13 e 4.

Em outro computador ou sessão, instalar de novo, em pasta própria **fora** deste repositório. Motores: `npm i hyperframes remotion @remotion/cli gsap motion lottie-web`. Skills: `npx skills add dono/repositorio`, só a que for usar.

## 9. Motion em vídeo

Vale para vídeo, criativo e Reel. Nos sites, seguir a seção 5.

Aplicar sempre e conferir **um por um** antes de entregar, dizendo ao Everton quais entraram: easing (nada linear), motion blur, pull back, parallax, match cut, track matte, wipe, glitch (só se o tema pedir), mask reveal, split text no ritmo da voz, grain leve, glow no elemento principal e som com peso sem cobrir a voz.

- **Retenção:** gancho no primeiro segundo e mudança visual a cada frase, com transição.
- **Legenda:** palavra por palavra, no ritmo da fala, longe dos botões do aplicativo.

## 10. Áudio confortável

- A voz fica sempre na frente: efeitos pelo menos 10 dB abaixo dela enquanto alguém fala.
- Poucos efeitos e suaves, cada um ligado a algo que acontece na tela. Nada estridente, nada repetido sem motivo.
- Volume final perto de -14 LUFS, com pico máximo de -1 dB, sem estourar.
- Entrada e saída de som com fade curto, sem estalo.
- Música só quando o projeto pedir, baixa e com licença para uso comercial.
- Em site, nada toca sozinho: som só depois do toque do visitante e com botão de desligar.
- Conferir com fone e no alto-falante do celular antes de publicar.

## 11. Estilo aprovado pelo Everton (31/12/2026)

Referência: `barbearia-do-vaqueiro-v2/`. Usar em todo site novo de barbearia e ir melhorando.

1. Abertura de cerca de 2 s: portas nas cores da casa se abrem e o logo voa para o topo (match cut).
2. Capa com foto real nítida: em cima no celular, na metade direita no computador. Sem foto boa, o poste animado é a capa.
3. Aviso "Aberto agora, fecha às" pelo fuso de Natal, só com horário confirmado.
4. Estrelas e nota juntas; número só quando confirmado.
5. Na primeira tela: três preços reais. Sem preço público, três serviços com "a combinar".
6. Um único botão de destaque: "Agendar meu corte".
7. Cartões de serviço com foto ou ícone e preço grande (ou "a combinar").
8. Escolha interativa: "Quem vai sentar na cadeira?" quando há preço por público; senão "Monte seu pedido".
9. História ou diferenciais em marcos, só com dado real.
10. Poste de barbeiro em linha (Hairline) em "Como agendar".

Tudo cabe em 390x844 até o link "Ver serviços". Versões novas vão para `<slug>-v2/` até o Everton mandar trocar.

**Botão "Quero este site":** toda prévia leva o dono ao WhatsApp da Sites Natal (`https://wa.me/message/C3MITHGCVMEXD1`), na faixa do topo, no aviso de demonstração e no rodapé. É o único link real de WhatsApp permitido; o número da empresa retratada continua mascarado.

## 12. Bordas, vidro e contraste (aprovado pelo Everton, 01/01/2027)

Vale para todo site novo e alterado, restaurante ou barbearia.

- **Sem bordas nem linhas retas.** Nada de `border`, separador de lista ou linha de destaque. Separe blocos com espaço e com fundo um pouco diferente.
- **Cantos arredondados em tudo.** Botões 20px, cartões 24 a 28px, imagens 22 a 26px, dialog 30px, rodapé com cantos de cima arredondados. Nada com canto vivo.
- **Cabeçalho em vidro de verdade.** Barra fixa flutuante, com margem dos lados. Transparente: `backdrop-filter: blur(3px) saturate(150%)`, com degradê leve e luz na borda de cima (`inset 0 1px 0 rgba(255,255,255,.45)`). Tem que dar para ver a foto por trás. Sem contorno.
- **Botões em vidro.** Botão secundário e Instagram: mesmo vidro da barra (blur de 3px, degradê, luz em cima). O botão de ação continua verde (`--cta`). O Instagram aparece como `IG: @conta` (dois pontos na vertical, com o arroba escrito).
- **Nome em 3D nítido.** Rosto em degradê branco para roxo e extrusão feita com `drop-shadow` em camadas, sem desfoque.
- **Profundidade.** Cartões com sombra em camadas que os fazem saltar da tela. A logo e o nome acompanham o mouse no celular e no computador.
- **Contraste alto.** Texto principal quase branco (`#f4eeee`) e texto secundário não mais escuro que `#efe8ea`. O rótulo pequeno (kicker) usa `#c4b5fd`, não o roxo puro. Texto sobre foto leva sombra.
- **Modelo de referência:** `modelo-restaurante/template.html`. Copiar dali antes de montar outro site.

## 13. Novo jeito de trabalhar: galeria própria, um site por vez (Everton, 01/01/2027)

Parar de produzir sites em escala. Cada empresa recebe um site montado com calma, a partir da nossa galeria em `galeria/`.

1. Abrir `galeria/index.html` e escolher o modelo pelo ramo e pelas fotos que a empresa tem.
2. Buscar as fotos **da empresa** antes de montar, nesta ordem: cardápio ou tabela de preços, ambiente, fachada, trabalho feito, equipe com autorização. Fontes: Instagram, Google e o próprio dono.
   - Só quando não achar, usar a foto de exemplo do modelo, com o aviso "Imagem ilustrativa" perto dela. Nunca apresentar foto de exemplo como sendo o salão, a equipe, a fachada ou o prato daquela empresa. Avisar o Everton quais ficaram de exemplo.
   - Lista do que trocar, arquivo por arquivo: `galeria/FOTOS.md`.
3. Copiar a pasta `galeria/<modelo>/` inteira (com `midia/`) para `<slug>/` e trocar nome, cores, fotos, textos e mapa. Tirar o `noindex` só se o Everton pedir.
4. Mudar pelo menos a cor, a letra do título e a cena, para dois clientes do mesmo ramo não saírem iguais.
5. Auditar (seção 7), mostrar ao Everton e só então começar o próximo.

| Modelo | Ramo | Cena da primeira tela | Foto que precisa pedir |
| --- | --- | --- | --- |
| `porta-aberta` | barbearia, salão, tatuagem | portas se abrem e a rolagem leva até a cadeira | cadeira ou salão, de frente |
| `prato-do-dia` | restaurante, pizzaria, açaí | trocar o prato muda a cor do site inteiro | cardápio e três pratos vistos de cima |
| `lanchonete` | lanchonete, hamburgueria, pastelaria | o hambúrguer se abre na rolagem; trocar a aba muda a cor | cardápio e lanches de perto |
| `sala-de-luz` | clínica de estética, pele, unhas, spa | bolhas e brilhos sobre o vídeo; a luz muda com o turno | procedimentos de perto, só mãos |
| `arara` | roupa, calçado, presente | a arara balança e a peça tocada vira destaque | cinco peças inteiras, fundo liso |

- **Modelo tem que ter vida** (pedido do Everton, 01/01/2027): foto em toda seção que mostra serviço, produto ou lugar; pelo menos um vídeo curto, mudo e leve (até 2 MB); algo que se mexe sozinho na primeira tela. Desenho no lugar de foto foi reprovado.
- **Cena da rolagem** (pedido do Everton, 01/01/2027): em todo modelo, uma cena anda quando a pessoa desce e volta ao contrário quando ela sobe. São dois vídeos lisos, ida e volta, sem moldura e com as bordas sumindo no fundo. Passa junto com o site: **nunca prender a rolagem**, nunca usar quadros soltos (ficou aos pulos). Vídeo tocando fica na galeria, mostrando o serviço sendo feito. Toda imagem se mexe sozinha, e o endereço do hero leva ícone de localização. Trocou o vídeo da cena: rodar `python3 galeria/cenas.py <modelo> <video>`.
- **Botão com identidade** (pedido do Everton, 01/01/2027): cada modelo tem formato de botão próprio, ligado ao ramo, com o mesmo ímã. Vale no lugar do botão de vidro da seção 12. Barbearia: poste girando e lâmina de aço. Restaurante: massa que afunda e comanda picotada. Clínica: gota de gel e pérola. Loja: etiqueta com cordão e jeans costurado. O principal continua verde. Modelo novo ganha um formato novo.
- Clínica sem roxo: o Everton não gostou.
- **Paleta na criação** (pedido do Everton, 01/01/2027): cada modelo tem 4 paletas de 3 cores no editor (`galeria/editor.html`, `PALETAS` em `galeria/montar.py`). A 1ª cor é a chamativa, a que puxa a compra; as outras duas dão apoio. Não criar cor de destaque extra. A paleta escolhida entra no prompt. O verde `#1ea855` é só o padrão da casa, não obrigatório.
- Foto de banco grátis: Pexels, sem rosto reconhecível e sem marca. Conferir a licença e anotar em `galeria/FOTOS.md`.
- **Setas e botões no computador** (reclamação repetida do Everton, 02/01/2027): antes de mostrar qualquer site, clicar de verdade nas setas e nas abas (mouse, no ponto central do botão) em telas baixas de notebook (1366x650, 1280x600, 1024x600), além de 1440x900 e 390x844. Seta coberta ou encostada em outra coisa é defeito. Testar só em tela alta não vale.
- **Melhoria volta para o modelo.** O que ficar melhor no site de um cliente entra também em `galeria/fonte/`, para o próximo já sair melhor.
- Editar em `galeria/fonte/`, depois rodar `python3 galeria/montar.py` e `node galeria/fotografar.js`. Não editar o `index.html` gerado de um modelo.
- Modelo novo só entra depois de aprovado. Fila: passeios e buggy, salão feminino, academia, pousada.
- **Situação:** estilo da galeria **aprovado pelo Everton em 01/01/2027** (versão com fotos e vídeos reais). Todo site novo parte de um destes modelos. As seções 11 e 12 continuam valendo.

## 14. O que as galerias ensinaram (estudo de 01/01/2027)

Entra no modelo oficial, somado às seções 2 a 12. Se houver conflito, valem as seções 2 a 12.

- **Hero:** uma cena só, tirada do negócio, ocupando perto de metade da tela. Teste: cobrindo o nome, ainda dá para saber o ramo? Se não der, refazer.
- **Ação na cena:** o cliente mexe em algo que ajuda a escolher (prato, turno, peça). Enfeite que só gira não conta.
- **Tipografia:** no máximo duas famílias. Título de 5 a 6 vezes o tamanho do texto, entrelinha de 0,85 a 1,05, quebra de linha escolhida à mão. Letra diferente por ramo.
- **Cor:** o fundo sai de um material do negócio (madeira, molho, tecido). Destaque em no máximo três tipos de elemento. Texto do botão verde em `#04180b`: branco sobre `#1ea855` não tem contraste suficiente.
- **Motion:** um momento forte por página; o resto fica quieto. Entrada com `cubic-bezier(.22,1,.36,1)`, resposta ao toque de 100 a 160 ms, nunca `transition: all`, nunca começar em `scale(0)`. Tudo que segue a rolagem volta quando o cliente sobe.
- **Cards:** variar tamanho e forma conforme o conteúdo. Evitar três cartões iguais em toda seção. Foto, nome, frase curta e valor.
- **CTA:** verbo e objeto ("Agendar meu corte", "Reservar peça"), o mesmo no menu e no hero. Botão aperta ao toque (`scale(.97)`).
- **Mapa:** fica ao lado do endereço e do horário, nas cores da marca, com botão de aproximar e de traçar rota. Mapa desenhado leva o aviso "Mapa ilustrativo"; no site do cliente, usar o endereço real.
- **Rodapé:** nome da empresa em letreiro grande que sobe letra por letra, com a hora de Natal.
- **Perguntas do cliente:** cada seção responde uma (o que faz, quanto custa, onde fica, como marco). Seção que não responde nada sai.

### De onde veio e o que pode usar

| Galeria | O que é grátis | Limite |
| --- | --- | --- |
| motionsites.ai | Ficha com `License: Free`; skill oficial `Motionsites-AI/claude-skill` | Pode usar em site de cliente. Não republicar prompts, fotos e vídeos deles. Coroa na miniatura é plano pago |
| 21st.dev | Ficha com `Template · Free`; busca de componentes | "Free" no título não basta: vários exigem plano pago. Conferir a licença do componente; `unknown` não copiar |
| getdesign.md | Leitura dos DESIGN.md | **Nunca gravar os arquivos deste serviço aqui:** o repositório é público e a licença proíbe republicar. Não imitar a marca analisada |
| skills.sh | Skills abertas | Conferir instalações, auditoria e código antes. Instalar só com o sim do Everton |

Skills recomendadas, ainda não instaladas: `emilkowalski/skills@emil-design-eng` (movimento) e `Motionsites-AI/claude-skill` (cenas). Não usar `leonxlnx/taste-skill@design-taste-frontend` sem falar com o Everton: ela roda um comando sozinha no fim de cada resposta.
