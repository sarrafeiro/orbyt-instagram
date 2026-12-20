"""Stories de 21/12 a 27/12/2026 (linha alto padrão, semana do Natal). python3 posts/stories_2026_12_21.py
Seg, qua e sex: o das 17:10 anuncia o post das 12:40 (já no ar). Ter e qui: anuncia o das 18:40. Sáb 18:10 anuncia o de 10:40.
"""
import os as _os, sys; RAIZ = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))); sys.path.insert(0, RAIZ)
from story import render
from carrossel import ficha
S = RAIZ + '/saida'
PN = 'post novo no perfil'
LB = 'link na bio'
MT = 'mais trocas no perfil'
L = [
 dict(nome='s01-seg-frase', tema='verde', olho='Semana do Natal', titulo='A ceia é quinta.<br><em>Ainda dá&nbsp;tempo.</em>', t=92,
      sub='Cê fala o cardápio. O NuPrato te guia em cada receita.', pe=LB),
 dict(nome='s02-seg-post', tema='escuro', olho='Post novo', titulo='O sal entra<br><em>e o suco&nbsp;fica.</em>', t=100,
      capa=f'{S}/75-salgar-na-vespera/01.png', pe=PN),
 dict(nome='s03-ter-ficha', tema='papel', olho='Salva esse', titulo='Sem vinho pro molho do assado?', t=84,
      visual=ficha('Faz assim', ['caldo de carne quente', '1 colher de vinagre de vinho', 'reduz uns minutos a mais'], rodape='fica menos encorpado, mas fica bom'), pe=MT),
 dict(nome='s04-ter-post', tema='creme', olho='Post novo', titulo='Manteiga<br><em>fora do&nbsp;fogo.</em>', t=104,
      capa=f'{S}/77-pure-de-restaurante/01.png', pe=PN),
 dict(nome='s05-qua-frase', tema='escuro', olho='Véspera da véspera', titulo='Confere a lista<br><em>da ceia&nbsp;hoje.</em>', t=92,
      sub='Faltou alguma coisa? O NuPrato troca pelo que cê tem.', pe=LB),
 dict(nome='s06-qua-post', tema='verde', olho='Post novo', titulo='Troca pelo que<br><em>tem na&nbsp;despensa.</em>', t=96,
      capa=f'{S}/78-faltou-no-dia-24/01.png', pe=PN),
 dict(nome='s07-qui-ficha', tema='papel', olho='Salva esse', titulo='Sem cream cheese pro cheesecake?', t=84,
      visual=ficha('Faz assim', ['mascarpone no lugar', 'mesma quantidade', 'fica ainda mais cremoso'], rodape='só não bate demais'), pe=MT),
 dict(nome='s08-qui-post', tema='creme', olho='Post novo', titulo='O fundo<br><em>é&nbsp;sabor.</em>', t=110,
      capa=f'{S}/80-molho-da-assadeira/01.png', pe=PN),
 dict(nome='s09-sex-frase', tema='verde', olho='Feliz Natal', titulo='Hoje a cozinha<br><em>pode&nbsp;descansar.</em>', t=92,
      sub='Amanhã cê fala o prato e o NuPrato te guia.', pe=LB),
 dict(nome='s10-sex-post', tema='escuro', olho='Post novo', titulo='Até 2 horas<br><em>fora da&nbsp;geladeira.</em>', t=96,
      capa=f'{S}/81-comida-fora-da-geladeira/01.png', pe=PN),
 dict(nome='s11-sab-oferta', tema='verde', selo=True, titulo='Escolhe o prato<br>do Réveillon.<br><em>A 1ª receita guiada é&nbsp;grátis.</em>', t=78, pe=LB),
 dict(nome='s12-sab-post', tema='creme', olho='Post novo', titulo='Molho branco<br><em>em 5&nbsp;minutos.</em>', t=104,
      capa=f'{S}/83-brunch-do-dia-26/01.png', pe=PN),
 dict(nome='s13-dom-ficha', tema='papel', olho='Domingo', titulo='Sem gruyère pro croque?', t=92,
      visual=ficha('Faz assim', ['muçarela pra derreter', 'parmesão ralado por cima', 'gratina igual'], rodape='o parmesão dá o gosto forte'), pe=MT),
 dict(nome='s14-dom-frase', tema='escuro', olho='Domingo à noite', titulo='Réveillon é quinta.<br><em>Bora&nbsp;planejar.</em>', t=96,
      sub='Cê fala pra quantos. O NuPrato ajusta cada receita.', pe=LB),
]
render(L, f'{S}/stories-2026-12-21')
