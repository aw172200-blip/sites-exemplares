# Sites Natal: regras do projeto

Prévias de site para empresas de Natal/RN. Cada site fica em `<slug>/index.html`, um arquivo só, em HTML, CSS e JS puros, português do Brasil. Aplique tudo abaixo em **todo site novo ou alterado, sem esperar o Everton pedir**. Na dúvida entre este arquivo e um plugin, vale este arquivo.

## 1. Ordem de uso dos plugins

| Etapa | Ferramenta | Como usar aqui |
| --- | --- | --- |
| 1. Criação | **Hallmark** (`/hallmark:hallmark`) | Direção visual de todo site novo. Em site que já existe, só `redesign` ou `audit`, e só quando pedido. |
| 1. Criação | **Astryx** (comando `astryx`) | Só em projeto React 19+. Nos sites em HTML puro, não converter para React: no máximo consultar como referência. Se faltar o comando: `npm i -g @astryxdesign/cli`. |
| 2. Componentes | **21st.dev** | **PENDENTE: exige login do Everton.** Enquanto não estiver conectado, pular a etapa e avisar. Os componentes são React: adaptar para HTML/CSS. |
| 3. Detalhe animado | **Hairline** (`/hairline-create`, `/hairline-adopt`) | No máximo uma figura de linha por site, ligada ao negócio (navalha, poste de barbeiro, buggy), nas cores da marca. |
| 4. Revisão final | **Unslop** (`/unslop:unslop`) | Auditoria com o site pronto, antes dos screenshots finais. |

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
- Foto que não é da empresa leva a legenda "foto ilustrativa".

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
