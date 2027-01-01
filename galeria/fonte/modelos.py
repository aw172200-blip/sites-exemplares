"""Conteúdo dos modelos da Galeria Sites Natal. Desenhos próprios em SVG; nenhuma arte ou texto de galeria de terceiros."""
import math, random

def mapa():
    ruas = ['M-20 120C120 80 220 190 360 150S620 60 740 130', 'M-20 330C140 280 260 350 400 300S640 330 740 260', 'M120 -20C90 120 190 240 150 520',
            'M390 -20C420 110 350 260 400 520', 'M580 -20C540 140 640 300 590 520', 'M-20 440C160 420 420 470 740 400']
    r = random.Random(7); q = ''
    for x in range(20, 700, 62):
        for y in range(20, 500, 58):
            if r.random() < .62:
                q += f'<rect x="{x+r.randint(-6,6)}" y="{y+r.randint(-6,6)}" width="{r.randint(26,44)}" height="{r.randint(22,38)}" rx="9"/>'
    return ('<svg viewBox="0 0 700 500" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><g fill="var(--fundo)" opacity=".38">' + q + '</g>'
            '<path d="M640 -20C600 120 690 260 650 520L760 520 760 -20Z" fill="var(--acento)" opacity=".28"/>'
            '<g fill="none" stroke="var(--superficie)" stroke-width="30" stroke-linecap="round">' + ''.join(f'<path d="{d}"/>' for d in ruas) + '</g>'
            '<g fill="none" stroke="var(--texto)" stroke-opacity=".2" stroke-width="18" stroke-linecap="round">' + ''.join(f'<path d="{d}"/>' for d in ruas) + '</g>'
            '<circle class="onda" cx="378" cy="235" r="62" fill="var(--acento)"/><path d="M378 246c-24-27-35-43-35-61a35 35 0 0 1 70 0c0 18-11 34-35 61z" fill="var(--acento)"/><circle cx="378" cy="185" r="13" fill="var(--fundo)"/></svg>')

def acoes(ver):
    return f'<div class="acoes"><button class="btn btn-cta" data-demo>{{{{CTA}}}}</button><a class="btn vidro" href="#servicos">{ver}</a><a class="btn vidro ig" href="#topo">IG: @conta</a></div>'

ESTR = '<div class="estrelas" aria-hidden="true">★★★★★</div>'

# ---------- 1. BARBEARIA ----------
lamp = ''.join(f'<circle cx="{x}" cy="{y}" r="8"/>' for x, y in [(262+i*46, 150) for i in range(7)] + [(240, 180+i*46) for i in range(5)] + [(560, 180+i*46) for i in range(5)])
ripas = ''.join(f'<rect x="{i*40}" y="-800" width="37" height="1270" rx="4"/>' for i in range(-30,50))
cena = f'''<svg viewBox="0 0 800 640" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><defs>
<linearGradient id="pd" x2="0" y2="1"><stop stop-color="#6b4428"/><stop offset="1" stop-color="#3a2214"/></linearGradient>
<linearGradient id="ch" x2="0" y2="1"><stop stop-color="#7a5636"/><stop offset="1" stop-color="#2a1a10"/></linearGradient>
<linearGradient id="es" x2="1" y2="1"><stop stop-color="#f6dfb4"/><stop offset=".55" stop-color="#b98a55"/><stop offset="1" stop-color="#8a6039"/></linearGradient>
<linearGradient id="co" x2="1"><stop stop-color="#3b1512"/><stop offset=".45" stop-color="#a63a2c"/><stop offset="1" stop-color="#5a1d17"/></linearGradient>
<linearGradient id="me" x2="1"><stop stop-color="#8d7657"/><stop offset=".4" stop-color="#fff1d4"/><stop offset="1" stop-color="#77603f"/></linearGradient>
<radialGradient id="lz"><stop stop-color="#ffdf9e" stop-opacity=".75"/><stop offset="1" stop-color="#ffdf9e" stop-opacity="0"/></radialGradient></defs>
<rect x="-1200" y="-800" width="3200" height="1440" fill="#2c1a0f"/><g fill="url(#pd)">{ripas}</g><path d="M-1200 470H2000V900H-1200Z" fill="url(#ch)"/>
<ellipse cx="400" cy="270" rx="380" ry="270" fill="url(#lz)"/>
<rect x="222" y="132" width="356" height="262" rx="34" fill="#4b2e1a"/><rect x="258" y="168" width="284" height="196" rx="20" fill="url(#es)"/>
<path d="M290 364L390 168H440L340 364Z" fill="#fff" opacity=".18"/><g fill="#fff3d2">{lamp}</g>
<rect x="150" y="404" width="500" height="26" rx="13" fill="#8a5a33"/><g fill="#d9b27a"><rect x="180" y="352" width="26" height="54" rx="9"/><rect x="600" y="360" width="22" height="46" rx="8"/></g><rect x="184" y="338" width="18" height="20" rx="6" fill="#a63a2c"/><rect x="570" y="346" width="20" height="60" rx="9" fill="#5d7f7a"/>
<ellipse cx="400" cy="606" rx="170" ry="24" fill="#000" opacity=".42"/>
<rect x="386" y="520" width="28" height="70" fill="url(#me)"/><ellipse cx="400" cy="594" rx="92" ry="17" fill="url(#me)"/>
<rect x="330" y="226" width="140" height="52" rx="25" fill="url(#co)"/><rect x="388" y="266" width="24" height="34" fill="url(#me)"/>
<rect x="312" y="290" width="176" height="172" rx="42" fill="url(#co)"/><g stroke="#3b1512" stroke-width="4" stroke-linecap="round" opacity=".55"><path d="M358 318V436M400 314V440M442 318V436"/></g>
<rect x="290" y="450" width="220" height="62" rx="30" fill="url(#co)"/><g fill="url(#me)"><rect x="262" y="398" width="34" height="98" rx="15"/><rect x="504" y="398" width="34" height="98" rx="15"/></g><g fill="#2b100d"><rect x="252" y="386" width="56" height="24" rx="12"/><rect x="492" y="386" width="56" height="24" rx="12"/></g>
<rect x="330" y="548" width="140" height="18" rx="9" fill="url(#me)"/></svg>'''
def serv_linha(itens):
    return ''.join(f'<article><div class="arte">{a}</div><h3>{n}</h3><p>{d}</p><span class="val">a combinar</span></article>' for n, d, a in itens)
i_tes = '<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" aria-hidden="true"><circle cx="34" cy="88" r="15"/><circle cx="86" cy="88" r="15"/><path class="g1" d="M43 76L82 20"/><path class="g2" d="M77 76L38 20"/></svg>'
i_nav = '<svg viewBox="0 0 120 120" aria-hidden="true"><g class="g1"><path d="M58 64L104 20C112 30 108 42 100 50L68 78Z" fill="currentColor"/></g><rect x="10" y="72" width="62" height="18" rx="9" transform="rotate(-8 40 80)" fill="var(--texto)"/><circle cx="64" cy="74" r="5" fill="var(--fundo)"/></svg>'
i_tom = '<svg viewBox="0 0 120 120" aria-hidden="true"><path d="M30 34Q60 18 90 34L84 100Q60 112 36 100Z" fill="currentColor"/><path d="M28 34Q60 50 92 34L88 20Q60 32 32 20Z" fill="var(--texto)"/><rect x="52" y="56" width="16" height="30" rx="8" fill="var(--fundo)"/></svg>'
barbearia = dict(slug='porta-aberta', titulo='Porta Aberta', ramo='barbearia', nome='Nome da Barbearia', menu='Serviços', cta='Agendar meu corte', cta_curto='Agendar',
  fontes='family=Big+Shoulders+Display:wght@800&family=Barlow:wght@400;600;700;800',
  icone='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#1a100a"/><rect x="11" y="5" width="10" height="22" rx="5" fill="#f6f0ee"/><path d="M11 13l10-5v5l-10 5zM11 22l10-5v5l-9 4z" fill="#b23a2c"/></svg>',
  css=''':root{--fundo:#1a100a;--superficie:#2f1d12;--acento:#e6b25f;--f-titulo:"Big Shoulders Display",sans-serif;--f-texto:Barlow,sans-serif;--peso:800;--letreiro:clamp(3rem,12.6vw,11.5rem)}
.hero{position:relative;height:calc(100svh - 36px);min-height:640px;overflow:hidden;perspective:1400px;display:flex;align-items:flex-end}
.cena{position:absolute;inset:0 0 10%}.cena svg{position:absolute;max-width:none;left:16%;width:100%;height:100%;overflow:visible;transform:scale(calc(1.02 + var(--p,0)*.34));transform-origin:50% 62%}
.hero::after{content:"";position:absolute;inset:38% 0 0;background:linear-gradient(transparent,rgba(26,16,10,.9) 52%,var(--fundo))}
.porta{position:absolute;z-index:2;top:0;bottom:0;width:50.2%;background:linear-gradient(90deg,#3d2314,#5b3820 50%,#3d2314);animation:abreE 1.9s var(--move) .25s both;visibility:hidden}
.porta.d{right:0;animation-name:abreD}.porta.e{left:0;transform-origin:0 50%}.porta.d{transform-origin:100% 50%}
.porta i{position:absolute;inset:9% 11% 34%;border-radius:28px;background:linear-gradient(125deg,rgba(255,220,160,.5),rgba(255,214,150,.14) 45%,rgba(255,220,160,.34))}
.porta b{position:absolute;top:58%;width:12px;height:17%;border-radius:8px;background:linear-gradient(90deg,#8d6a35,#ffe3a6,#8d6a35)}.porta.e b{right:20px}.porta.d b{left:20px}
@keyframes abreE{0%{transform:none;visibility:visible}99%{visibility:visible}100%{transform:rotateY(-104deg);visibility:hidden}}@keyframes abreD{0%{transform:none;visibility:visible}99%{visibility:visible}100%{transform:rotateY(104deg);visibility:hidden}}
.hero .wrap{position:relative;z-index:3;padding-bottom:clamp(24px,5vh,56px);display:grid;gap:14px}.hero h1{font-size:clamp(3.5rem,11.5vw,9.4rem);line-height:.84;text-transform:uppercase}.hero p{font-size:clamp(17px,1.6vw,21px);max-width:40ch}
.poste{position:absolute;z-index:3;right:max(28px,calc(50vw - 590px));bottom:12%;width:54px;height:250px;border-radius:27px;overflow:hidden;background:#f6f0ee;box-shadow:inset 9px 0 16px rgba(0,0,0,.34),inset -9px 0 16px rgba(0,0,0,.34),0 20px 40px rgba(0,0,0,.45)}
.poste::before{content:"";position:absolute;inset:-120px 0 0;background:repeating-linear-gradient(-32deg,#b23a2c 0 20px,#f6f0ee 20px 40px,#2f5a8c 40px 60px,#f6f0ee 60px 80px);animation:gira 3.2s linear infinite;mix-blend-mode:multiply}@keyframes gira{to{transform:translateY(94.34px)}}
.serv{display:grid;grid-template-columns:1.35fr 1fr 1fr;gap:16px;margin-top:44px}.serv article{display:flex;flex-direction:column;padding:26px;border-radius:28px;background:var(--superficie)}.serv article:first-child{background:#7f281e}
.arte{height:150px;color:var(--acento);margin-bottom:auto}.arte svg{height:130px;width:130px}.serv h3{font-size:34px;margin-top:24px}.serv p{color:var(--texto2);margin:8px 0 16px}.val{font:800 26px/1 var(--f-titulo);color:#ffd48c}
.arte .g1,.arte .g2{transform-origin:60px 50px;transition:transform .45s var(--entra)}@media(hover:hover){.serv article:hover .g1{transform:rotate(9deg)}.serv article:hover .g2{transform:rotate(-9deg)}}
.escolha{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:28px;padding:22px 26px;border-radius:28px;background:var(--superficie)}.escolha b{font-size:20px;margin-right:auto}.escolha button{min-height:48px;padding:10px 20px;border-radius:18px;background:var(--fundo);font-weight:700;transition:background-color .2s ease}.escolha button[aria-pressed=true]{background:var(--acento);color:var(--fundo)}.escolha p{flex-basis:100%;color:var(--texto2)}
@media(max-width:820px){.poste{display:none}.serv{grid-template-columns:1fr 1fr}.serv article:first-child{grid-column:span 2}.serv article{padding:20px}.arte{height:110px}.arte svg{height:92px;width:92px}.serv h3{font-size:28px}.cena{bottom:27%}.cena svg{left:-70%;width:240%;height:94%;top:6%}}''',
  js='''const hero=$('.hero');window.aoRolar=y=>{if(!calmo)hero.style.setProperty('--p',Math.min(1,y/innerHeight).toFixed(3))};
const fala={Adulto:'Corte pensado para a sua rotina. Você combina os detalhes na cadeira.','Criança':'Diga a idade na mensagem para a barbearia reservar o tempo certo.','Cabelo e barba':'Os dois serviços no mesmo horário, sem precisar voltar.'};
$$('.escolha button').forEach(b=>b.onclick=()=>{$$('.escolha button').forEach(x=>x.setAttribute('aria-pressed',x===b));$('#fala').textContent=fala[b.textContent]});''',
  hero=f'''<section class="hero" id="topo"><div class="cena">{cena}</div><div class="porta e" aria-hidden="true"><i></i><b></b></div><div class="porta d" aria-hidden="true"><i></i><b></b></div><div class="poste" aria-hidden="true"></div>
<div class="wrap">{ESTR}<h1 class="nome"><span class="linha"><span>Nome da</span></span><span class="linha"><span>Barbearia</span></span></h1><p>A cadeira está pronta. Bairro, Natal/RN. Horário a combinar.</p>{acoes("Ver serviços")}</div></section>''',
  servicos=f'''<section class="bloco" id="servicos"><div class="wrap"><h2>Nossos serviços</h2><div class="serv">{serv_linha([("Corte","Na tesoura ou na máquina, do seu jeito.",i_tes),("Barba","Desenho, toalha e acabamento na navalha.",i_nav),("Corte e barba","Tudo no mesmo horário.",i_tom)])}</div>
<div class="escolha"><b>Quem vai sentar na cadeira?</b><button aria-pressed="true">Adulto</button><button aria-pressed="false">Criança</button><button aria-pressed="false">Cabelo e barba</button><p id="fala" aria-live="polite">Corte pensado para a sua rotina. Você combina os detalhes na cadeira.</p></div></div></section>''',
  h_valores='Serviços e valores', valores=['Corte', 'Barba', 'Corte e barba', 'Acabamento'], h_galeria='Por dentro da barbearia', fotos=['fachada ou salão, na horizontal', 'barbeiro trabalhando', 'corte pronto', 'detalhe da cadeira'],
  h_como='Como agendar', passos=[('Escolha o serviço', 'Corte, barba ou os dois.'), ('Mande o horário', 'Diga o dia e o turno que preferir.'), ('Sente na cadeira', 'A barbearia confirma pelo WhatsApp.')],
  faq=[('Precisa marcar horário?', 'A barbearia informa aqui se atende com hora marcada, por ordem de chegada ou dos dois jeitos.'), ('Quais formas de pagamento?', 'A combinar com a barbearia.'), ('Atende criança?', 'A barbearia confirma a idade mínima e o valor.')])

# ---------- 2. RESTAURANTE ----------
def espalha(n, rmax, seed, minimo=15):
    r = random.Random(seed); pts = []
    for _ in range(4000):
        a, d = r.random()*math.tau, rmax*math.sqrt(r.random()); x, y = 300+d*math.cos(a), 300+d*math.sin(a)
        if all((x-p[0])**2+(y-p[1])**2 > minimo**2 for p in pts): pts.append((round(x), round(y), r.randint(0, 359)))
        if len(pts) == n: break
    return pts
pizza = '<circle cx="300" cy="300" r="222" fill="#c27a34"/><circle cx="300" cy="300" r="213" fill="#dd9c4b"/><circle cx="300" cy="300" r="190" fill="#c4371f"/><circle cx="300" cy="300" r="184" fill="#f6c75a"/>'
pizza += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="18" fill="#fde7a8" transform="rotate({g} {x} {y})"/>' for x, y, g in espalha(22, 160, 3, 42))
pizza += ''.join(f'<g transform="translate({x} {y}) rotate({g})"><circle r="27" fill="#9c2416"/><circle r="23" fill="#c93c26"/><circle cx="-8" cy="-6" r="4" fill="#e7705a"/><circle cx="8" cy="5" r="3" fill="#e7705a"/></g>' for x, y, g in espalha(12, 148, 11, 74))
pizza += ''.join(f'<path d="M0-17C13-9 13 9 0 17-13 9-13-9 0-17Z" fill="#2f7a38" transform="translate({x} {y}) rotate({g})"/>' for x, y, g in espalha(11, 155, 21, 78))
pizza += '<g stroke="#a5601f" stroke-width="5" stroke-linecap="round" opacity=".55"><path d="M300 92V508M120 196L480 404M120 404L480 196"/></g>'
acai = '<circle cx="300" cy="300" r="216" fill="#7a4a25"/><circle cx="300" cy="300" r="198" fill="#4f2e16"/><circle cx="300" cy="300" r="186" fill="#3c1147"/><path d="M180 250C230 170 380 170 420 250S360 400 300 380 150 330 180 250Z" fill="#571b66"/><path d="M230 260C270 215 350 225 370 270" fill="none" stroke="#7c3590" stroke-width="16" stroke-linecap="round"/>'
acai += ''.join(f'<g transform="translate({300+128*math.cos(a):.0f} {300+128*math.sin(a):.0f})"><circle r="33" fill="#f3dc97"/><circle r="27" fill="#fbf0c4"/><g fill="#b99a4d"><circle cx="0" cy="-7" r="2.6"/><circle cx="6" cy="4" r="2.6"/><circle cx="-6" cy="4" r="2.6"/></g></g>' for a in [math.radians(200+i*27) for i in range(6)])
acai += ''.join(f'<g transform="translate({300+118*math.cos(a):.0f} {300+118*math.sin(a):.0f}) rotate({math.degrees(a)+90:.0f})"><path d="M0-34C26-34 32-6 0 36-32-6-26-34 0-34Z" fill="#e2333f"/><path d="M0-18C10-18 12-4 0 18-12-4-10-18 0-18Z" fill="#f7a5a0"/></g>' for a in [math.radians(10+i*34) for i in range(4)])
acai += ''.join(f'<rect x="{x-8}" y="{y-5}" width="{12+g%7}" height="10" rx="5" fill="{["#d79a4a","#b9762d","#edc07a"][g%3]}" transform="rotate({g} {x} {y})"/>' for x, y, g in espalha(60, 74, 5, 13))
moq = '<circle cx="300" cy="300" r="222" fill="#2e211c"/><circle cx="300" cy="300" r="204" fill="#4a352c"/><circle cx="300" cy="300" r="190" fill="#e8862a"/><path d="M150 300C170 190 300 150 400 190S470 360 380 430 150 420 150 300Z" fill="#f2a23e"/>'
moq += ''.join(f'<g transform="translate({x} {y}) rotate({g})" fill="none" stroke-width="13"><ellipse rx="40" ry="33" stroke="{c}"/><ellipse rx="33" ry="26" stroke="{k}" stroke-width="4"/></g>' for x, y, g, c, k in [(222,232,20,'#c8321f','#ef7a5e'),(392,250,70,'#3f8f3c','#94c86b'),(300,402,10,'#c8321f','#ef7a5e'),(196,352,50,'#3f8f3c','#94c86b')])
moq += ''.join(f'<g transform="translate({x} {y}) rotate({g})"><rect x="-58" y="-34" width="116" height="68" rx="28" fill="#fff3df"/><path d="M-36-16Q0-4 36-16M-36 2Q0 14 36 2M-30 20Q0 30 30 20" fill="none" stroke="#e7cfa9" stroke-width="5" stroke-linecap="round"/></g>' for x, y, g in [(300,300,-18),(404,354,38),(284,170,8)])
moq += ''.join(f'<circle cx="{x}" cy="{y}" r="{5+g%4}" fill="{["#2f7a38","#5aa047"][g%2]}"/>' for x, y, g in espalha(46, 170, 9, 20))
def prato(f): return f'<svg viewBox="0 0 600 600" aria-hidden="true"><circle cx="300" cy="300" r="290" fill="#fff8ec"/><circle cx="300" cy="300" r="262" fill="#efe1cc"/><circle cx="300" cy="300" r="250" fill="#fff8ec"/>{f}</svg>'
PR = [('Pizza','Massa aberta na hora',pizza,'#8c1f14','#651209','#ffc857'),('Açaí','Montado do seu jeito',acai,'#4b1a5a','#33103f','#ffb3c7'),('Moqueca','Chega borbulhando',moq,'#0f5148','#0a3a34','#ffb454')]
restaurante = dict(slug='prato-do-dia', titulo='Prato do Dia', ramo='restaurante, lanchonete e delivery', nome='Nome do Restaurante', menu='Cardápio', cta='Pedir pelo WhatsApp', cta_curto='Pedir',
  fontes='family=Bowlby+One&family=Figtree:wght@400;600;700;800', icone='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#8c1f14"/><circle cx="16" cy="16" r="10" fill="#fff8ec"/><circle cx="16" cy="16" r="6" fill="#ffc857"/></svg>',
  css='''@property --fundo{syntax:"<color>";inherits:true;initial-value:#8c1f14}@property --superficie{syntax:"<color>";inherits:true;initial-value:#651209}
:root{--fundo:#8c1f14;--superficie:#651209;--acento:#ffc857;--f-titulo:"Bowlby One",sans-serif;--f-texto:Figtree,sans-serif;--peso:400;--letreiro:clamp(1.45rem,6.3vw,5.3rem);transition:--fundo .6s ease,--superficie .6s ease}
h2{letter-spacing:-.01em;line-height:1.02;font-size:clamp(1.9rem,4.6vw,3.5rem)}
.hero{position:relative;min-height:calc(100svh - 36px);overflow:hidden;display:grid;align-items:end;padding:96px 0 clamp(22px,4vh,48px)}
.gigante{position:absolute;left:0;right:0;top:clamp(92px,13vh,140px);text-align:center;font:400 clamp(4.4rem,22.5vw,21rem)/.8 var(--f-titulo);color:var(--acento);letter-spacing:-.04em;white-space:nowrap}
.gigante span{display:inline-block}.gigante.troca span{animation:salta .55s var(--entra) both;animation-delay:calc(var(--i)*35ms)}@keyframes salta{from{transform:translateY(40%) rotate(5deg);opacity:0}}
.mesa{position:absolute;left:50%;top:54%;width:min(64vh,46vw,620px);aspect-ratio:1;translate:-50% -46%;filter:drop-shadow(0 34px 34px rgba(0,0,0,.42))}
.mesa>div{position:absolute;inset:0;transition:transform .8s var(--entra),opacity .35s ease;transform:translateX(70vw) rotate(150deg);opacity:0}.mesa>.saiu{transform:translateX(-70vw) rotate(-150deg)}.mesa>.ativo{transform:rotate(var(--giro,0deg));opacity:1}
.hero .wrap{position:relative;z-index:3;display:flex;justify-content:space-between;align-items:flex-end;gap:24px}.quem{max-width:330px;display:grid;gap:12px}.hero h1{font-size:clamp(1.8rem,3vw,2.7rem);line-height:1.02}
.lado{max-width:330px;display:grid;gap:16px;justify-items:end;text-align:right}.sabores{display:flex;gap:6px;padding:6px;border-radius:22px}.sabores button{min-height:46px;padding:8px 18px;border-radius:17px;font-weight:700;transition:background-color .2s ease,color .2s ease}.sabores [aria-pressed=true]{background:var(--acento);color:#2a0c06}
.lado .acoes{justify-content:flex-end}#frase{font-size:20px;font-weight:600}
.menu{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:120px}.menu article{padding:0 24px 26px;border-radius:28px;background:var(--superficie);text-align:center}.menu svg{width:min(230px,76%);margin:-84px auto 18px;filter:drop-shadow(0 18px 18px rgba(0,0,0,.36));transition:transform .6s var(--entra)}.menu h3{font-size:25px}.menu p{color:var(--texto2);margin:8px 0 14px}.val{font-weight:800;color:var(--acento);font-size:19px}
@media(hover:hover){.menu article:hover svg{transform:rotate(24deg) scale(1.04)}}
@media(max-width:820px){.hero{padding-top:84px;min-height:max(calc(100svh - 36px),770px)}.gigante{top:96px;font-size:24vw}.mesa{width:min(80vw,42vh);top:37%}.hero .wrap{flex-direction:column;align-items:stretch;gap:14px}.quem,.lado{max-width:none}.lado{justify-items:start;text-align:left;gap:12px}.lado .acoes{justify-content:flex-start}.sabores{order:-1}#frase{display:none}.menu{grid-template-columns:1fr;gap:100px}}''',
  js='''const P=[['Pizza','Massa aberta na hora','#8c1f14','#651209','#ffc857'],['Açaí','Montado do seu jeito','#4b1a5a','#33103f','#ffb3c7'],['Moqueca','Chega borbulhando','#0f5148','#0a3a34','#ffb454']];
let at=0;const pr=$$('.mesa>div'),bs=$$('.sabores button'),gi=$('#gigante'),raiz=document.documentElement.style;
const letras=t=>{gi.innerHTML=[...t].map((c,i)=>`<span style="--i:${i}">${c}</span>`).join('');gi.classList.remove('troca');void gi.offsetWidth;gi.classList.add('troca');gi.style.top=t==='Açaí'?(innerWidth>820?'clamp(128px,19vh,180px)':'124px'):'';gi.style.fontSize=t.length>6?(innerWidth>820?'clamp(4rem,16vw,15rem)':'17.5vw'):''};
const troca=n=>{if(n===at)return;pr[at].className='saiu';pr.forEach((p,i)=>{if(i!==at&&i!==n)p.className=''});pr[n].className='ativo';bs.forEach((b,i)=>b.setAttribute('aria-pressed',i===n));at=n;const[a,f,c1,c2,c3]=P[n];letras(a);$('#frase').textContent=f;raiz.setProperty('--fundo',c1);raiz.setProperty('--superficie',c2);raiz.setProperty('--acento',c3)};
bs.forEach((b,i)=>b.onclick=()=>troca(i));window.aoRolar=y=>{if(!calmo)$('.mesa').style.setProperty('--giro',(y*.09).toFixed(1)+'deg')};''',
  hero=f'''<section class="hero" id="topo"><div class="gigante" id="gigante" aria-hidden="true"><span>Pizza</span></div><div class="mesa" aria-hidden="true">{"".join(f'<div class="{"ativo" if i==0 else ""}">{prato(p[2])}</div>' for i,p in enumerate(PR))}</div>
<div class="wrap"><div class="quem">{ESTR}<h1 class="nome">Nome do Restaurante</h1><p>Bairro, Natal/RN. Horário a combinar.</p></div><div class="lado"><div class="sabores vidro" role="group" aria-label="Escolha o prato">{"".join(f'<button aria-pressed="{"true" if i==0 else "false"}">{p[0]}</button>' for i,p in enumerate(PR))}</div><p id="frase" aria-live="polite">Massa aberta na hora</p>{acoes("Ver cardápio")}</div></div></section>''',
  servicos='<section class="bloco" id="servicos"><div class="wrap"><h2>O que sai da cozinha</h2><div class="menu">'+''.join(f'<article>{prato(p[2])}<h3>{p[0]}</h3><p>{p[1]}.</p><span class="val">a combinar</span></article>' for p in PR)+'</div></div></section>',
  h_valores='Cardápio e valores', valores=['Pizza grande', 'Açaí 500 ml', 'Moqueca para dois', 'Bebidas'], h_galeria='Direto da cozinha', fotos=['o prato mais pedido, visto de cima', 'salão ou balcão', 'preparo', 'embalagem do delivery'],
  h_como='Como pedir', passos=[('Escolha o prato', 'Veja o cardápio e o que combina com a fome.'), ('Chame no WhatsApp', 'Informe o endereço e a forma de pagamento.'), ('Receba ou retire', 'O restaurante confirma o tempo de entrega.')],
  faq=[('Faz entrega?', 'O restaurante informa aqui os bairros e a taxa.'), ('Dá para reservar mesa?', 'A combinar com o restaurante.'), ('Tem opção sem carne?', 'O restaurante confirma quais pratos do cardápio atendem.')])

# ---------- 3. CLÍNICA ----------
folhas = ''.join(f'<path d="M0 0C-26-34-18-92 0-126 18-92 26-34 0 0Z" transform="translate(668 470) rotate({g}) scale({s})"/>' for g, s in [(-58,.9),(-34,1.15),(-10,1.35),(14,1.25),(38,1.05),(62,.85)])
janela = f'''<svg viewBox="0 0 800 640" preserveAspectRatio="xMidYMax slice" role="img" aria-label="Ilustração de uma sala de espera com janela, poltrona e planta"><defs><clipPath id="jn"><path d="M210 470V250a170 170 0 0 1 340 0V470Z"/></clipPath></defs>
<path class="parede" d="M0 0H800V640H0Z"/><path class="piso" d="M0 520H800V640H0Z"/>
<g clip-path="url(#jn)"><rect class="ceu" x="200" y="60" width="360" height="420"/><circle class="sol" cx="380" cy="230" r="46"/><path class="duna" d="M190 400C260 330 330 350 390 380S520 340 570 370V480H190Z"/><path class="mar" d="M190 430C280 412 350 444 430 428S540 424 580 436V490H190Z"/></g>
<path d="M192 470V250a188 188 0 0 1 376 0V470h-18V250a170 170 0 0 0-340 0V470Z" fill="#f3fbf8"/><rect x="178" y="464" width="404" height="22" rx="11" fill="#f3fbf8"/>
<path class="luz" d="M214 500H546L700 640H120Z"/>
<ellipse cx="160" cy="602" rx="150" ry="16" fill="#04262d" opacity=".4"/><g fill="#08303a"><rect x="76" y="570" width="16" height="34" rx="8"/><rect x="226" y="570" width="16" height="34" rx="8"/></g><path d="M58 400a50 50 0 0 1 50-50h104a50 50 0 0 1 50 50v130H58Z" fill="#ff9d7c"/><rect x="34" y="452" width="60" height="124" rx="30" fill="#f5845f"/><rect x="226" y="452" width="60" height="124" rx="30" fill="#f5845f"/><rect x="82" y="496" width="156" height="56" rx="26" fill="#ffb59b"/><rect x="120" y="410" width="84" height="76" rx="24" fill="#f3fbf8" transform="rotate(-7 160 450)"/>
<ellipse cx="668" cy="604" rx="80" ry="12" fill="#04262d" opacity=".4"/><g fill="#3fae85">{folhas}</g><path d="M614 462H722L708 588a18 18 0 0 1-18 16H646a18 18 0 0 1-18-16Z" fill="#f3fbf8"/></svg>'''
clinica = dict(slug='sala-de-luz', titulo='Sala de Luz', ramo='clínica, consultório e bem-estar', nome='Nome da Clínica', menu='Atendimento', cta='Agendar consulta', cta_curto='Agendar',
  fontes='family=Gabarito:wght@600&family=Nunito+Sans:wght@400;600;700;800', icone='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#0b3d49"/><path d="M8 25V15a8 8 0 0 1 16 0v10z" fill="#ffd98a"/></svg>',
  css=''':root{--fundo:#0b3d49;--superficie:#135363;--acento:#ffcf8a;--f-titulo:Gabarito,sans-serif;--f-texto:"Nunito Sans",sans-serif;--peso:600;--letreiro:clamp(2.2rem,11vw,10rem)}
.hero{display:grid;grid-template-columns:5fr 7fr;min-height:calc(100svh - 36px)}.fala{display:flex;flex-direction:column;justify-content:center;gap:20px;padding:110px clamp(20px,4vw,64px) 40px max(20px,calc(50vw - 590px))}
.hero h1{font-size:clamp(3rem,6vw,5.6rem);line-height:.94;letter-spacing:-.03em}.fala>p{font-size:clamp(17px,1.5vw,20px);max-width:34ch}
.sala{position:relative;overflow:hidden;border-radius:0 0 0 64px;--c1:#8fd3ea;--sl:#fff0b8;--sy:0px;--pa:#1c6678;--pi:#2a7c8c;--mr:#3aa7b8;--lz:.26}.sala svg{position:absolute;inset:0;width:100%;height:100%}
.sala.tarde{--c1:#ffb27d;--sl:#ffe08f;--sy:88px;--pa:#7a4a4b;--pi:#96605a;--mr:#c9727a;--lz:.36}.sala.noite{--c1:#122a52;--sl:#f4f1e2;--sy:-34px;--pa:#123247;--pi:#1a4258;--mr:#1d4a78;--lz:.12}
.parede{fill:var(--pa)}.piso{fill:var(--pi)}.ceu{fill:var(--c1)}.sol{fill:var(--sl);transform:translateY(var(--sy));transition:transform 1.1s var(--entra),fill .8s ease}.duna{fill:#f2d9a4}.noite .duna{fill:#51637f}.mar{fill:var(--mr)}.luz{fill:#ffe9b0;opacity:var(--lz)}.parede,.piso,.ceu,.duna,.mar,.luz{transition:fill .8s ease,opacity .8s ease}
.turno{position:absolute;left:50%;bottom:22px;translate:-50%;width:max-content;max-width:calc(100% - 24px);padding:14px;border-radius:26px;background:var(--fundo);text-align:center;box-shadow:0 18px 40px rgba(0,0,0,.3)}.turno b{display:block;margin-bottom:10px}.turno div{display:flex;gap:6px}.turno button{min-height:46px;padding:8px 20px;border-radius:18px;font-weight:700;background:var(--superficie);transition:background-color .2s ease,color .2s ease}.turno [aria-pressed=true]{background:var(--acento);color:#2b1a05}
.atende{display:grid;grid-template-columns:4fr 6fr;gap:clamp(28px,6vw,90px)}.atende details{border-radius:28px;background:var(--superficie);margin-bottom:12px;overflow:hidden}.atende summary{display:flex;align-items:center;gap:18px;padding:20px 24px;cursor:pointer;list-style:none}.atende summary::-webkit-details-marker{display:none}.atende h3{font-size:clamp(1.4rem,2.6vw,2rem)}.atende summary svg{flex:none;width:56px;height:56px;color:var(--acento)}.atende details p{padding:0 24px 8px 98px;color:var(--texto2)}.atende details span{display:block;padding:0 24px 24px 98px;font-weight:800;color:var(--acento)}
@media(max-width:820px){.hero{display:flex;flex-direction:column}.sala svg{top:44px;height:calc(100% - 44px)}.sala{background:var(--pa);transition:background-color .8s ease;order:-1;flex:1 1 42svh;min-height:350px;border-radius:0 0 40px 40px}.fala{padding:20px 20px 24px;gap:12px;flex:none}.hero h1{font-size:13vw}.turno{bottom:14px;padding:10px 12px}.turno b{font-size:15px;margin-bottom:6px}.turno button{min-height:44px;padding:6px 16px}.atende{grid-template-columns:1fr}.atende details p,.atende details span{padding-left:24px}}''',
  js='''const sala=$('#sala');$$('.turno button').forEach(b=>b.onclick=()=>{$$('.turno button').forEach(x=>x.setAttribute('aria-pressed',x===b));sala.className='sala '+b.dataset.t;$('#pref').textContent='Turno escolhido: '+b.textContent.toLowerCase()+'. A clínica confirma o horário.'});''',
  hero=f'''<section class="hero" id="topo"><div class="fala">{ESTR}<h1 class="nome"><span class="linha"><span>Nome da</span></span><span class="linha"><span>Clínica</span></span></h1><p>Entre, respire, sente. A gente cuida do resto. Bairro, Natal/RN.</p>{acoes("Ver atendimentos")}</div>
<div class="sala" id="sala">{janela}<div class="turno" role="group" aria-label="Melhor turno"><b>Qual turno fica melhor?</b><div><button data-t="manha" aria-pressed="true">Manhã</button><button data-t="tarde" aria-pressed="false">Tarde</button><button data-t="noite" aria-pressed="false">Noite</button></div></div></div></section>''',
  servicos='<section class="bloco" id="servicos"><div class="wrap atende"><div><h2>Como podemos ajudar</h2><p class="lede" id="pref" aria-live="polite">Toque em um atendimento para ver o que levar e quanto tempo reservar.</p></div><div>'+''.join(f'<details name="at"{" open" if i==0 else ""}><summary><svg viewBox="0 0 56 56" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{s}</svg><h3>{a}</h3></summary><p>{b}</p><span>Valor a combinar</span></details>' for i,(a,b,s) in enumerate([
    ('Primeira consulta','Leve um documento e, se tiver, exames recentes. A clínica informa a duração.','<path d="M12 46V24a16 16 0 0 1 32 0v22z"/><path d="M28 46V30"/>'),
    ('Retorno','Para acompanhar o que foi combinado na consulta anterior.','<path d="M44 20A18 18 0 1 0 46 32"/><path d="M46 10v11H35"/>'),
    ('Exames e procedimentos','A clínica lista aqui só o que realmente faz, com o preparo de cada um.','<path d="M28 8C18 22 13 28 13 35a15 15 0 0 0 30 0c0-7-5-13-15-27z"/>')]))+'</div></div></section>',
  h_valores='Atendimentos e valores', valores=['Primeira consulta', 'Retorno', 'Exames', 'Convênios aceitos'], h_galeria='Conheça o espaço', fotos=['recepção ou sala de espera', 'consultório', 'equipe, com autorização', 'fachada'],
  h_como='Como agendar', passos=[('Escolha o atendimento', 'Se tiver dúvida, pergunte na mensagem.'), ('Diga o melhor turno', 'Manhã, tarde ou noite.'), ('Receba a confirmação', 'Com data, endereço e o que levar.')],
  faq=[('Aceita convênio?', 'A clínica informa aqui a lista de convênios confirmada.'), ('Quem atende?', 'Nome e registro profissional entram só com dados confirmados.'), ('Posso remarcar?', 'A combinar com a clínica, pelo WhatsApp.')])

# ---------- 4. LOJA ----------
cab = '<path d="M100 34V20a10 10 0 1 1 10 10" fill="none" stroke="#dfe6f5" stroke-width="5" stroke-linecap="round"/><path d="M40 66L100 34 160 66" fill="none" stroke="#dfe6f5" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
PECAS = [('Camiseta','<path d="M66 54Q100 78 134 54L186 84 168 128 148 118V254Q100 266 52 254V118L32 128 14 84Z" fill="#ff8a5c"/><path d="M66 54Q100 92 134 54" fill="none" stroke="#d9633a" stroke-width="7"/><path d="M52 150Q100 162 148 150V176Q100 188 52 176Z" fill="#ffe2b8"/>'),
 ('Vestido','<path d="M70 54Q100 92 130 54L142 62Q136 112 138 138L176 296Q100 322 24 296L62 138Q64 112 58 62Z" fill="#ffd166"/><path d="M62 138Q100 150 138 138L141 154Q100 166 58 154Z" fill="#e08d2e"/><g fill="#fff3d0"><circle cx="80" cy="200" r="7"/><circle cx="118" cy="188" r="7"/><circle cx="100" cy="236" r="7"/><circle cx="62" cy="262" r="7"/><circle cx="142" cy="260" r="7"/></g>'),
 ('Camisa','<path d="M68 54L100 76 132 54 182 88 190 206 160 210 150 126V268Q100 280 50 268V126L40 210 10 206 18 88Z" fill="#7cc6d6"/><path d="M68 54L100 76 84 102ZM132 54L100 76 116 102Z" fill="#d9f2f6"/><path d="M100 80V272" stroke="#4a98aa" stroke-width="5"/><g fill="#fff"><circle cx="100" cy="122" r="4.5"/><circle cx="100" cy="160" r="4.5"/><circle cx="100" cy="198" r="4.5"/><circle cx="100" cy="236" r="4.5"/></g>'),
 ('Bermuda','<path d="M46 66H154L172 226 112 236 100 138 88 236 28 226Z" fill="#8fbf6b"/><path d="M46 66H154L157 90H43Z" fill="#5f9142"/><path d="M92 90Q88 116 78 124M108 90Q112 116 122 124" fill="none" stroke="#f2f7ea" stroke-width="5" stroke-linecap="round"/>'),
 ('Jaqueta','<path d="M66 54Q100 74 134 54L184 86 192 226 160 230 150 134V244H50V134L40 230 8 226 16 86Z" fill="#d84a4a"/><path d="M66 54L100 244 134 54Q100 78 66 54Z" fill="#fbe9da"/><path d="M50 230H94V250H50ZM106 230H150V250H106Z" fill="#8f2626"/><g fill="#8f2626"><rect x="60" y="168" width="28" height="8" rx="4"/><rect x="112" y="168" width="28" height="8" rx="4"/></g>')]
def peca(d): return f'<svg viewBox="0 0 200 320" aria-hidden="true">{cab}{d}</svg>'
loja = dict(slug='arara', titulo='Arara', ramo='loja de roupa, calçado e presente', nome='Nome da Loja', menu='Novidades', cta='Reservar peça', cta_curto='Reservar',
  fontes='family=Unbounded:wght@700&family=Albert+Sans:wght@400;600;700;800', icone='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="9" fill="#1b2c55"/><path d="M16 11V9a2 2 0 1 1 2 2M6 20l10-8 10 8z" fill="none" stroke="#ffb48f" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/></svg>',
  css=''':root{--fundo:#1b2c55;--superficie:#28407a;--acento:#ffb48f;--f-titulo:Unbounded,sans-serif;--f-texto:"Albert Sans",sans-serif;--peso:700;--letreiro:clamp(1.9rem,9vw,8.2rem)}
h2{font-size:clamp(1.8rem,4.2vw,3.2rem);letter-spacing:-.04em;line-height:1.06}
.hero{position:relative;min-height:calc(100svh - 36px);display:flex;flex-direction:column;justify-content:space-between;gap:16px;padding:112px 0 clamp(22px,4vh,46px);overflow:hidden}
.trilho{position:relative;overflow-x:auto;scrollbar-width:none;cursor:grab}.trilho::-webkit-scrollbar{display:none}.trilho.puxa{cursor:grabbing}
.pecas{position:relative;display:flex;width:max-content;min-width:100%;justify-content:center;gap:clamp(6px,1.6vw,26px);padding:0 max(20px,4vw)}.pecas::before{content:"";position:absolute;left:0;right:0;top:3px;height:14px;border-radius:7px;background:linear-gradient(#f4f7ff,#8fa1c9)}
.pecas button{width:clamp(150px,min(15.5vw,27vh),250px);border-radius:28px;transform-origin:50% 12px;transform:rotate(var(--r,0deg));filter:drop-shadow(0 20px 16px rgba(4,10,30,.34))}.pecas svg{width:100%;transition:transform .45s var(--entra);transform-origin:50% 6%}.pecas [aria-pressed=true] svg{transform:translateY(14px) scale(1.07)}
.pe{display:grid;grid-template-columns:7fr 4fr;gap:28px;align-items:end}.hero h1{font-size:clamp(2.6rem,min(7vw,11vh),6.6rem);letter-spacing:-.055em;line-height:.94}.pe p{max-width:40ch}.esq{display:grid;gap:14px}
.etq{justify-self:end;width:min(330px,100%);padding:20px 24px 20px;border-radius:26px;background:var(--acento);color:#2a1206}.etq strong{display:block;font:700 27px/1.1 var(--f-titulo);letter-spacing:-.03em}.etq p{margin:6px 0 0}.etq small{font-size:15px;font-weight:700}
.vitrine{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;margin-top:44px}.vitrine article{grid-column:span 2;display:flex;flex-direction:column;justify-content:flex-end;padding:22px;border-radius:28px;background:var(--superficie)}.vitrine article:nth-child(-n+2){grid-column:span 3}.vitrine svg{height:230px;margin:0 auto 18px;transform-origin:50% 5%;transition:transform .5s var(--entra)}.vitrine div{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap}.vitrine h3{font-size:20px;letter-spacing:-.03em}.val{font-weight:800;color:var(--acento)}
@media(hover:hover){.vitrine article:hover svg{transform:rotate(4deg)}}
@media(max-width:820px){.hero{padding-top:96px}.pecas{justify-content:flex-start}.pecas button{width:min(46vw,23vh)}.pe{grid-template-columns:1fr;gap:14px}.etq{order:-1;justify-self:stretch;width:auto;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;padding:14px 20px}.etq strong{font-size:21px}.etq p{display:none}.hero h1{font-size:12.4vw}.vitrine article,.vitrine article:nth-child(-n+2){grid-column:span 3;padding:16px}.vitrine article:last-child{grid-column:span 6}.vitrine svg{height:160px}.vitrine h3{font-size:16px}}''',
  js='''const tr=$('#trilho'),ps=$$('.pecas button');let x0=null,s0=0,andou=false,ang=0,vel=0,ult=0,roda=false;
const balanca=()=>{vel+=-ang*.045;vel*=.93;ang+=vel;ps.forEach((p,i)=>p.style.setProperty('--r',(ang*(1-.07*(i%3))).toFixed(2)+'deg'));if(Math.abs(ang)+Math.abs(vel)>.03)requestAnimationFrame(balanca);else{roda=false;ps.forEach(p=>p.style.setProperty('--r','0deg'))}};
const empurra=f=>{if(calmo)return;vel+=Math.max(-1.4,Math.min(1.4,f));if(!roda){roda=true;requestAnimationFrame(balanca)}};
tr.addEventListener('scroll',()=>{empurra((tr.scrollLeft-ult)*.03);ult=tr.scrollLeft},{passive:true});
tr.onpointerdown=e=>{if(e.pointerType==='mouse'){x0=e.clientX;s0=tr.scrollLeft;andou=false}};addEventListener('pointermove',e=>{if(x0===null)return;const d=e.clientX-x0;if(Math.abs(d)>5){andou=true;tr.classList.add('puxa')}if(andou){tr.scrollLeft=s0-d;empurra(e.movementX*.05)}});addEventListener('pointerup',()=>{x0=null;tr.classList.remove('puxa')});
ps.forEach(p=>p.onclick=()=>{if(andou){andou=false;return}ps.forEach(q=>q.setAttribute('aria-pressed',q===p));$('#peca').textContent=p.getAttribute('aria-label');empurra(.7)});
tr.scrollLeft=ps[1].offsetLeft-(innerWidth-ps[1].offsetWidth)/2;ult=tr.scrollLeft;setTimeout(()=>empurra(1.3),350);''',
  hero=f'''<section class="hero" id="topo"><div class="trilho" id="trilho"><div class="pecas" role="group" aria-label="Arara de peças">{"".join(f'<button aria-label="{n}" aria-pressed="{"true" if i==1 else "false"}">{peca(d)}</button>' for i,(n,d) in enumerate(PECAS))}</div></div>
<div class="wrap pe"><div class="esq">{ESTR}<h1 class="nome"><span class="linha"><span>Nome da</span></span><span class="linha"><span>Loja</span></span></h1><p>Passe a mão na arara e toque na peça. Bairro, Natal/RN. Horário a combinar.</p>{acoes("Ver novidades")}</div><div class="etq" aria-live="polite"><strong id="peca">Vestido</strong><p>Tamanhos e cores confirmados pela loja.</p><small>Preço a combinar</small></div></div></section>''',
  servicos='<section class="bloco" id="servicos"><div class="wrap"><h2>Chegou na loja</h2><div class="vitrine">'+''.join(f'<article>{peca(d)}<div><h3>{n}</h3><span class="val">a combinar</span></div></article>' for n,d in PECAS)+'</div></div></section>',
  h_valores='Peças e valores', valores=['Camisetas', 'Vestidos', 'Camisas', 'Jaquetas'], h_galeria='A loja por dentro', fotos=['vitrine ou interior', 'peça no corpo', 'detalhe do tecido', 'equipe ou provador'],
  h_como='Como reservar', passos=[('Escolha a peça', 'Toque na arara ou na vitrine.'), ('Mande o tamanho', 'A loja confere se tem no estoque.'), ('Prove ou receba', 'Retire na loja ou combine a entrega.')],
  faq=[('Tem troca?', 'A loja informa aqui o prazo e as condições.'), ('Faz entrega?', 'A combinar com a loja.'), ('Quais formas de pagamento?', 'A combinar com a loja.')])

MODELOS = [barbearia, restaurante, clinica, loja]
