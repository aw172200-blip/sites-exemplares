# Fotos e vídeos dos modelos

Cada modelo guarda suas imagens em `galeria/<modelo>/midia/`. Para trocar, salve a foto da empresa **com o mesmo nome** na pasta `midia/` do site novo.

Exemplos do [Pexels](https://www.pexels.com/license/): uso comercial livre, sem crédito obrigatório. Foto com rosto reconhecível ou marca pede autorização, por isso escolhemos mãos, pratos, roupas e ambientes. O número identifica a foto no Pexels.

**Cena que anda com a rolagem** (`cena-ida.mp4`, `cena-volta.mp4`, `cena.jpg`): gerada por `python3 galeria/cenas.py <modelo> <video> [inicio] [segundos]`. Exemplos do Pexels: barbearia 9738001, restaurante 19043388, clínica 8955653 (trecho sem rosto), loja 8322525.

| Modelo | Arquivo | O que pôr da empresa | Exemplo (Pexels) |
| --- | --- | --- | --- |
| porta-aberta | `cadeira.mp4` + `cadeira.jpg` | vídeo de 8 s ou foto do salão, com a cadeira de frente | vídeo 9798847 |
| porta-aberta | `corte`, `barba`, `completo` (`.webp`) | serviços feitos na casa | 2014809, 7447145, 19287846 |
| porta-aberta | `foto1` a `foto4` | ambiente e fachada | 30547746, 18702143, 15461411, 8867166 |
| porta-aberta | `madeira.jpg` | textura da porta, pode manter | 6488932 (recorte) |
| prato-do-dia | `pizza`, `acai`, `camarao` (`.webp`) | três pratos da casa, vistos de cima, fundo recortado | 6488932, 14167805, 18510254 |
| prato-do-dia | `cardapio.webp` | foto do cardápio (bloco já pronto no código, comentado) | sem exemplo |
| prato-do-dia | `fogo.mp4` + `fogo.jpg` | cozinha funcionando | vídeo 19043388 |
| prato-do-dia | `foto1` a `foto4` | pratos, salão, fachada | 32252190, 13630440, 17848752, 3186736 |
| sala-de-luz | `creme.mp4` + `creme.jpg` | vídeo de 8 s de um procedimento, só mãos e produto | vídeo 4350888 |
| sala-de-luz | `limpeza`, `hidratacao`, `unhas` (`.webp`) | procedimentos feitos na casa, com autorização | 6724517, 4046316, 3997391 |
| sala-de-luz | `foto1` a `foto3` | produtos, espaço e fachada | 4735942, 208504, 30229020 |
| arara | `camiseta-*`, `vestido-*` | cinco peças inteiras, fundo recortado | 8148576, 38337242, 8532616, 19895956, 19895977 |
| arara | `foto1` a `foto4` | vitrine e interior | 5490970, 8396726, 36074834, 3858268 |
| porta-aberta | `corte-vivo.mp4` + `.jpg` | corte sendo feito, de perto | vídeo 7686515 |
| prato-do-dia | `queijo.mp4`, `panela.mp4` + `.jpg` | a comida sendo feita na cozinha | vídeos 3939628, 9984064 |
| sala-de-luz | `esmalte.mp4` + `.jpg` | procedimento sendo feito, só mãos | vídeo 3997849 |
| arara | `araras.mp4`, `dobra.mp4` + `.jpg` | a loja e a peça sendo embalada | vídeos 8195083, 7855136 |

## lanchonete

Fotos de lanche geradas por IA pelo Everton (ilustrativas), 02/01/2027. `bebida.webp` é a mesma garrafa sem marca do Prato do Dia. No site de cliente, entram as fotos da empresa.
